# Agent Skills and Change Gate

Repository skills live in `.agents/skills/`; `.claude/skills/` contains copies for Claude Code. Keep both copies in sync when a skill changes.

`AGENTS.md` defines when each skill is mandatory.

## Enable the CI gate

The Muse GitHub App could not create a workflow file, so the workflow is stored at `docs/change-gate-workflow.yml`. Move or copy it to `.github/workflows/change-gate.yml` in GitHub, then require the `Change gate` check in branch protection for `main`.

Once enabled, the workflow fails a pull request that changes guarded game files without a new council report under `docs/council/` and a new approval record under `docs/approvals/`.
