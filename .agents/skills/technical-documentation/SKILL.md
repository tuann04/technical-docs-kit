---
name: technical-documentation
description: Create, review, or update engineering documentation using Diataxis, arc42, C4, ADR and RFC templates. Use for technical docs, architecture, API references, operational guides, and changes affecting documented behavior.
---

# Technical documentation

## Workflow

1. Inspect existing documentation, source code, configuration and tests. Identify audience, purpose and scope.
2. Select exactly one primary document type using the routing table below. Split mixed-purpose documents when useful.
3. Read the matching file in `templates/` and `references/standards.md`. Preserve required headings in order. Replace every TODO placeholder with verified content; use an explicit Not applicable with a reason where needed.
4. Verify commands, paths, interfaces, defaults and error behavior against source or authoritative references. Distinguish current behavior from proposals. Never invent evidence or claim a command was tested when it was not.
5. Use concise active voice, descriptive headings, fenced code with language identifiers, relative links and tables only for meaningful comparisons. Define acronyms on first use. No marketing filler.
6. For architecture use arc42; prefer C4 context/container diagrams, adding component or dynamic views only when useful. Use Mermaid with clearly labeled relationships and trust boundaries where relevant.
7. For decisions use ADR; for proposed changes use RFC. Do not silently rewrite accepted decisions: supersede them with a linked ADR.
8. Update related documents and navigation. Do not duplicate authoritative API schemas or configuration tables unnecessarily. Never include real credentials or sensitive data.
9. Run `python3 scripts/validate_docs.py`; run Markdownlint, Vale and link checks as described in README when available. Report checks not run and unresolved facts.

## Routing

| Purpose | Directory | Template |
| --- | --- | --- |
| Learn by doing | docs/tutorials/ | tutorial.md |
| Accomplish a task | docs/guides/ | guide.md |
| Look up facts or API behavior | docs/reference/ | reference.md |
| Understand concepts | docs/explanation/ | explanation.md |
| Describe system architecture | docs/architecture/ | architecture.md |
| Record a decision | docs/architecture/adr/ | adr.md |
| Propose a change | docs/rfcs/ | rfc.md |

Use the most specific matching directory. Keep one H1 per document. Required H2 headings are exact and ordered; extra H2 headings are allowed. README.md is reserved for navigation, not substantive documents.

## Completion criteria

The document answers its intended question, contains all required sections, uses verified technical claims, has no unresolved template placeholders, and passes available checks. A passing CI is not proof of factual accuracy; human review remains necessary.
