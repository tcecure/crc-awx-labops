# Training — CMMC Level 1

57 labs across six families, worked one pod per student on a Windows Server 2022
member server. Start with [Lab environment](platform/Lab-Environment.md) if you
are new to the setup.

## Lab families

| Family | Labs | Graded on | Pages |
| --- | --- | --- | --- |
| [Access Control (AC)](ac/AC-Overview.md) | 12 | AD state + two evidence folders | [catalog](ac/AC-Lab-Catalog.md) · [verification](ac/AC-Verification.md) · [reset](ac/AC-Reset-Process.md) · [instructor](ac/AC-Instructor-Guide.md) |
| [Identification and Authentication (IA)](ia/IA-Overview.md) | 12 | AD state, host policy, scheduled task, evidence | [catalog](ia/IA-Lab-Catalog.md) · [verification](ia/IA-Verification.md) · [reset](ia/IA-Reset-Process.md) · [instructor](ia/IA-Instructor-Guide.md) |
| [System and Information Integrity (SI)](si/SI-Overview.md) | 12 | Analysis records with a content floor | [catalog](si/SI-Lab-Catalog.md) · [verification](si/SI-Verification.md) · [reset](si/SI-Reset-Process.md) · [instructor](si/SI-Instructor-Guide.md) |
| [System and Communications Protection (SC)](sc/SC-Overview.md) | 12 | Live pfSense config + records | [catalog](sc/SC-Lab-Catalog.md) · [validation](sc/SC-Validation-Framework.md) · [deployment](sc/SC-Deployment-Guide.md) · [instructor](sc/SC-Instructor-Guide.md) · [troubleshooting](sc/SC-Troubleshooting.md) |
| [Media Protection (MP)](mp/MP-Overview.md) | 3 | The VHDX volume itself + records | [catalog](mp/MP-Lab-Catalog.md) · [verification](mp/MP-Verification.md) · [reset](mp/MP-Reset-Process.md) · [instructor](mp/MP-Instructor-Guide.md) |
| [Physical Protection (PE)](pe/PE-Overview.md) | 6 | Completed seeded records | [catalog](pe/PE-Lab-Catalog.md) · [verification](pe/PE-Verification.md) · [reset](pe/PE-Reset-Process.md) · [instructor](pe/PE-Instructor-Guide.md) |

The per-pod progression is `AC → IA → SI → SC → MP → PE`; the next family is
seeded only when the current one is fully passed
([Auto-Advance-Families](Auto-Advance-Families.md)). Every family follows
Seed → Verify → Training Tracker → Reset and preserves PodNN isolation.

## Platform

- [Lab environment](platform/Lab-Environment.md) — pods, member servers, the
  shared DCs, isolation, and the failure modes staff hit most.
- [Verification and tracking](platform/Verification-and-Tracking.md) — how a lab
  is graded, why file names are exact, and how to read a failure reason.
- [DigitalRCC portal](platform/Portal.md) — credentials, progress, the per-cohort
  document repository, support tickets, and the staff views.
- [CyDeploy](platform/CyDeploy.md) — staged, not installed on any pod.
