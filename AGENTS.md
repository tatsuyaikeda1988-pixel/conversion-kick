# Repository Agent Rules

These rules apply in every environment that works on this repository.

## Mandatory skills

- Before implementing any change to design, balance, UI layout, presentation, wording shown to players, or mechanics, use `.agents/skills/game-design-audit-council/SKILL.md` first, then `.agents/skills/common-sense-design-gate/SKILL.md`.
- Present the council result to the repository owner and implement only after explicit approval. This includes owner-proposed changes and follow-up tweaks.
- For a device-visible defect, reload, navigation reset, invisible element, wrong sound, or a reported fix that did not appear, use `.agents/skills/device-report-diagnosis/SKILL.md` before redesign or rebuild.
- Pure bug fixes may go direct only when the cause is verified and no design, balance, UI, presentation, or mechanics decision is being made. If unsure, treat it as a design change.

## Required records

- Save each council result under `docs/council/YYYY-MM-DD-short-name.md` using `docs/council/TEMPLATE.md`.
- Save the owner's approval under `docs/approvals/YYYY-MM-DD-short-name.md` using `docs/approvals/TEMPLATE.md`, or link the approval record in the pull request.
- A pull request that changes guarded paths must include the council report and approval record in the same pull request. CI enforces this.

## Implementation rules

- Implement exact numeric instructions at full strength. The council checks side effects; it does not dilute the owner's stated numbers or specified form.
- Do not claim a device fix is complete from code reading or builder verification alone. State what was verified, what remains device-unconfirmed, and the build identifier.
- Do not regress saved data. Append-only identifiers and save formats stay append-only unless a migration is explicitly approved and tested.
- Do not put secrets, tokens, private keys, or personal data in skills, reports, or commits.
