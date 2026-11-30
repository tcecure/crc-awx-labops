# System and Information Integrity (SI) — overview

Third family (**AC → IA → SI → SC → MP → PE**). Twelve analysis labs: the
student reads seeded artifacts — scan reports, scan logs, GPO exports, event
exports — and writes their findings back as a completion record.

| Item | Value |
| --- | --- |
| Labs | 12 (M1-L1 … M4-L3) |
| Worked on | `PODXX-SRV` |
| Artifact folder | `C:\CyberLab\PodXX\SI-Artifacts\` |
| Seed / verify / reset | `seed-cmmc-si.yml`, `verify-cmmc-si.yml`, `reset-si-labs.yml` |
| CMMC | SI.L1-3.14.1, 3.14.2, 3.14.4, 3.14.5 |

SI grades **files only** — there is no live system state to read — so the
verifier enforces a minimum content length to stop an empty or one-line file
passing. Every lab needs its seed marker `_LAB_READY_SI-MX-LY.txt` present; if it
is missing the lab reads as "not seeded" rather than failed.

Pages: [Lab catalog](SI-Lab-Catalog.md) · [Verification](SI-Verification.md) ·
[Reset](SI-Reset-Process.md) · [Instructor guide](SI-Instructor-Guide.md)
