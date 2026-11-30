# AC validation framework

`verify_ac_dc` reads directory state over WinRM; `verify_ac_ws` covers the
workstation-mode variant. Results are per pod, per lab, with a reason string.

| Lab | Pass condition |
| --- | --- |
| L1.1 | `PXX-ex.employee` exists, is disabled and is not in Finance |
| L1.2 | `PXX-hr.user1` is not in Finance and is in HR |
| L1.3 | `PXX-it.helpdesk` is not in IT-Admins |
| L2.1 | `PXX-new.user1` exists and is enabled |
| L2.2 | `PXX-consult.user1` is not in Consulting and is in Sales |
| L2.3 | `PXX-fin.user1` is disabled, sits in the Terminated OU and has no groups beyond Domain Users |
| L3.1 | `PXX-sales.user1` is in the Sales OU |
| L3.2 | `IT-Admins` does not contain `All-Staff` |
| L3.3 | Password-reset delegation is present on the Staff OU |
| L4.1 | `PXX-contractor.user1` is disabled **or** has an `AccountExpirationDate` |
| L4.2 | `C:\CyberLab\PodXX\Lab4-2\review.csv` exists and is larger than 0 bytes |
| L4.3 | `Lab4-3` holds `enabled_users.csv`, `group_memberships.csv`, `review_summary.txt`, none empty, no file in the folder empty, and `enabled_users.csv` is no longer the seeded `placeholder` |

Typical reasons: `still enabled`, `not in Terminated OU (DN=...)`,
`still has groups: Finance,All-Staff`, `review.csv exists but is empty`,
`enabled_users.csv still contains only the seeded placeholder`.

Evidence files are written on the session host, so a verify run after **Sync Pod
Evidence** reflects them; a run before it does not.

```bash
ansible-playbook playbooks/verify-cmmc-ac.yml -i inventories/prod.ini -e pods=4
```
