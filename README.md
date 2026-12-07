# Technical documentation kit

A repository-local agent skill and GitHub Actions quality gate.

## Install

Extract the archive, then copy its contents into the repository root. Inspect
existing files first: merge `AGENTS.md`, lint configuration, and workflows
rather than overwriting your project's policies. The archive includes hidden
folders. For Claude Code, copy the skill folder into `.claude/skills/` as well
if native skill discovery is needed; the canonical version remains in `.agents/skills/`.

Run the following from the repository root:

```sh
python3 -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/validate_docs.py
```

Optional local lint checks (requires Node.js and Vale respectively):

```sh
npx --yes markdownlint-cli2
vale docs
```

Commit the files and open a pull request. In GitHub repository settings, create
or edit a branch protection rule or ruleset for the target branch and require
the `docs` status check once it appears. The workflow alone does not block merges.

## Usage

Ask the agent to use `technical-documentation` and describe the desired document.
Copy the appropriate template into its routed directory in `docs/`, replace
placeholders, and add it to the relevant index. Existing docs may need migration.

The validator checks one H1, required ordered H2 headings, empty sections,
placeholder markers and basic inline local link targets. It does not check
remote URLs, anchors, reference-style links, diagram correctness, or factual
accuracy. Markdownlint and Vale add formatting and a small custom style rule.
The templates are local conventions inspired by Diataxis, arc42, C4 and ADR.

The workflow runs on every PR so the required check is not skipped by path filters.
Action tags are versioned but not pinned to immutable commit SHAs; review and pin
these before use in a security-sensitive repository. Review third-party action
compatibility with your GitHub environment.
