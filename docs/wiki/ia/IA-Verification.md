# IA validation framework

`verify_ia_dc` reads directory state over WinRM and the session host's state via
the evidence sync. Most labs require **both** the real change and a record of it.

| Lab | Pass condition |
| --- | --- |
| M1-L1 | `PXX-FrontDesk` disabled, individual accounts created, evidence file present |
| M1-L2 | `PXX-tom.davis` disabled, no groups beyond Domain Users, in the Terminated OU |
| M1-L3 | Generic accounts disabled and the inventory CSV present |
| M2-L1 | The backup scheduled task runs as `PXX-svc_backup`, not as a human account |
| M2-L2 | Device list updated and a configuration record written |
| M2-L3 | Service-account descriptions populated and the matrix CSV present |
| M3-L1 | Policy report exported and the evidence file present |
| M3-L2 | On the session host: minimum length met, complexity on, lockout threshold set |
| M3-L3 | `PXX-d.chen` carries the must-change-password flag, evidence present |
| M4-L1 | Hardening standard updated, evidence present |
| M4-L2 | SNMP device configuration record created |
| M4-L3 | The script's hardcoded password is replaced by a vault reference, and both the vault entry and the evidence exist |

## Two reasons worth knowing

- **M3-L2** reads the session host's local policy out of the synced `HostState`.
  Before the first sync it reports `no session host state collected yet; run Sync
  Pod Evidence` — that is a plumbing state, not a student error.
- **M2-L1** can still credit with
  `task retarget waived (requires admin on shared DC)`. That waiver is a leftover
  of the shared-DC era; on member servers the student can retarget the task
  themselves, and `tcecure/crc-awx-labops#47` removes the need for it. New pods
  should not rely on the waiver.

```bash
ansible-playbook playbooks/verify-cmmc-ia.yml -i inventories/prod.ini -e pods=4
```
