# Documentation policy

For any documentation creation or update, read and follow
`.agents/skills/technical-documentation/SKILL.md` before writing.

- Use the matching template and document type under `docs/`.
- Verify claims, commands and identifiers against the implementation.
- Update affected documentation when public behavior or architecture changes.
- Do not expose credentials, private data or internal secrets.
- Run `python3 scripts/validate_docs.py` before completing documentation changes.
- Do not claim checks passed unless they actually ran.
- Do not weaken CI rules to make a change pass.
