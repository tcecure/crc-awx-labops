# SI validation framework

`verify_si_dc` checks, per lab: the seed marker exists, the completion record
exists under the exact name, and the record is long enough to be real work.

| Lab | Required file(s) | Minimum size |
| --- | --- | --- |
| M1-L1 | `SI-M1-L1_Completed.txt` | 100 bytes |
| M1-L2 | `SI-M1-L2_Completed.txt` | 100 bytes |
| M1-L3 | `SI-M1-L3_Completed.txt` or `.csv` | — (presence) |
| M2-L1 | `SI-M2-L1_Completed.txt` | 50 bytes |
| M2-L2 | `SI-M2-L2_Completed.txt` | 50 bytes |
| M2-L3 | `SI-M2-L3_Completed.txt` **and** `SI-M2-L3_Remediation_Ticket.txt` | 50 bytes each |
| M3-L1 … M4-L2 | `SI-MX-LY_Completed.txt` | 50 bytes |
| M4-L3 | `SI-M4-L3_Completed.txt` | 100 bytes |

Reasons you will see: `lab not seeded (marker missing)`,
`SI-M2-L1_Completed.txt not found`, `completion file too short (incomplete)`,
`ticket file too short`.

The size floor is deliberate: SI has no system state to inspect, so content
length is the only signal distinguishing an answer from a placeholder. It is not
a quality check — an instructor still reads M4-L3.

```bash
ansible-playbook playbooks/verify-cmmc-si.yml -i inventories/prod.ini -e pods=4
```
