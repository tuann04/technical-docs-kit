"""Validate the repository's documentation contract using only Python stdlib."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / 'scripts/docs-schema.json').read_text())


def prose(source):
    lines = []
    fence = None
    for line in source.splitlines():
        match = re.match(r'^\s*(`{3,}|~{3,})(.*)$', line)
        if fence:
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                fence = None
            continue
        if match:
            fence = match[1]
            lines.append("[code block]")
            continue
        lines.append(line)
    return '\n'.join(lines)


def validate(path, root=ROOT, schema=SCHEMA):
    errors = []
    rel = path.relative_to(root).as_posix()
    source = prose(path.read_text(encoding='utf-8'))
    source = re.sub(r'<!--.*?-->', '', source, flags=re.S)
    headings = re.findall(r'^##\s+(.+?)\s*#*\s*$', source, re.M)
    if len(re.findall(r'^#\s+\S', source, re.M)) != 1:
        errors.append('Expected exactly one H1')
    if re.search(r'\b(?:TODO|TBD|FIXME)\b\s*:', source):
        errors.append('Unresolved template placeholder')
    if path.name != 'README.md':
        route = next((k for k in sorted(schema, key=len, reverse=True) if rel.startswith(f'docs/{k}/')), None)
        if route is None:
            errors.append('Unknown document type; use a supported docs directory')
        else:
            required = schema[route]
            actual = [h for h in headings if h in required]
            if actual != required:
                errors.append('Required H2 headings missing, duplicated or out of order: ' + ', '.join(required))
            sections = re.split(r'^##\s+(.+?)\s*#*\s*$', source, flags=re.M)
            for h, body in zip(sections[1::2], sections[2::2]):
                if h in required and not body.strip():
                    errors.append(f'Empty section: {h}')
    # Inline Markdown links (not reference-style links or remote URLs).
    for dest in re.findall(r'\]\(\s*<?([^\s)>]+)>?(?:\s+"[^"]*")?\s*\)', source):
        url = urlsplit(dest)
        if url.scheme or url.netloc or not url.path:
            continue
        target = root / unquote(url.path.lstrip('/')) if url.path.startswith('/') else path.parent / unquote(url.path)
        if not target.resolve().is_relative_to(root.resolve()):
            errors.append(f'Link escapes repository: {dest}')
        elif not target.exists():
            errors.append(f'Broken local link: {dest}')
    return errors


def main():
    paths = sorted((ROOT / 'docs').rglob('*.md'))
    if not paths:
        print('No documentation found', file=sys.stderr)
        return 1
    failures = 0
    for path in paths:
        for error in validate(path):
            print(f'{path.relative_to(ROOT)}: {error}', file=sys.stderr)
            failures += 1
    print(f'Checked {len(paths)} documents; {failures} errors.')
    return bool(failures)


if __name__ == '__main__':
    sys.exit(main())
