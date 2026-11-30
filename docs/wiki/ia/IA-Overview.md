# Identification and Authentication (IA) — overview

Second family (**AC → IA → SI → SC → MP → PE**). Twelve labs mixing real
directory work with written evidence: shared and generic accounts, non-person
entities, password policy, and credentials left in defaults or in scripts.

| Item | Value |
| --- | --- |
| Labs | 12 (M1-L1 … M4-L3) |
| Worked on | `PODXX-SRV` (ADUC and `ActiveDirectory` module as LDAP clients) |
| Artifact folder | `C:\CyberLab\PodXX\IA-Artifacts\` |
| Account prefix | `PXX-` (Pod04 → `P04-tom.davis`) |
| Seed / verify / reset | `seed-cmmc-ia.yml`, `verify-cmmc-ia.yml`, `reset-ia-labs.yml` |
| CMMC | IA.L1-3.5.1, 3.5.2 |

Two labs depend on the session host rather than the directory: M2-L1 (a scheduled
task on `PODXX-SRV`) and M3-L2 (the host's local password policy). Both were
unworkable on the old shared-DC layout and are the reason the member servers
exist — see [Lab environment](../platform/Lab-Environment.md).

Pages: [Lab catalog](IA-Lab-Catalog.md) · [Verification](IA-Verification.md) ·
[Reset](IA-Reset-Process.md) · [Instructor guide](IA-Instructor-Guide.md)
