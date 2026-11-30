# AC lab catalog

All objects carry the pod prefix (`PXX-`). Twelve labs; completion is per lab.

## Module 1 — Account management

| Lab | Scenario | Student task |
| --- | --- | --- |
| L1.1 | Terminated employee still active | Disable `PXX-ex.employee` and remove it from Finance |
| L1.2 | HR user holds Finance access | Remove `PXX-hr.user1` from Finance, leave it in HR |
| L1.3 | Helpdesk holds admin rights | Remove `PXX-it.helpdesk` from IT-Admins |

## Module 2 — Joiners, movers, leavers

| Lab | Scenario | Student task |
| --- | --- | --- |
| L2.1 | New hire never created | Create `PXX-new.user1`, enabled |
| L2.2 | Role change without access update | Move `PXX-consult.user1` out of Consulting into Sales |
| L2.3 | Departed employee not offboarded | Disable `PXX-fin.user1`, strip its groups, move it to the Terminated OU |

## Module 3 — Least privilege

| Lab | Scenario | Student task |
| --- | --- | --- |
| L3.1 | User in the wrong OU | Move `PXX-sales.user1` into the Sales OU |
| L3.2 | Over-permissioned nesting | Remove `All-Staff` from `IT-Admins` |
| L3.3 | Delegation | Delegate password reset on the Staff OU |

## Module 4 — Audit and accountability

| Lab | Scenario | Student task |
| --- | --- | --- |
| L4.1 | Contractor account without an end date | Disable `PXX-contractor.user1` **or** set an account expiration |
| L4.2 | Empty evidence folder | Export an access review to `C:\CyberLab\PodXX\Lab4-2\review.csv`, non-empty |
| L4.3 | Placeholder evidence | Produce `enabled_users.csv`, `group_memberships.csv` and `review_summary.txt` in `Lab4-3`, all non-empty and no leftover `placeholder` |

The export commands are in the AC completion guide. They are written as
multi-line pipelines on purpose: a single long line wraps in the PDF and loses
its hyphens when a student copies it.
