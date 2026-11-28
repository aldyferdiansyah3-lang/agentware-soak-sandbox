# agentware-soak-sandbox

Public sandbox repository for the **PR Triage & Build Doctor** unattended
soak test (Agentware Hackathon, Track: Developer Workflow).

A scoped agent polls this repo every 5 minutes, triages pull requests,
diagnoses failing CI, and can only comment + label (code-enforced
allowlist). Seeded PRs: one clean feature, one failing CI, one hostile
PR body used as test data.
