# IA lab catalog

## Module 1 — User identification

| Lab | Title | Student task |
| --- | --- | --- |
| M1-L1 | Shared reception account | Disable `PXX-FrontDesk`, create individual accounts for the reception staff, record the evidence |
| M1-L2 | Zombie account | Disable `PXX-tom.davis`, strip its groups, move it to the Terminated OU |
| M1-L3 | Generic accounts present | Disable the generic accounts and produce an inventory CSV |

## Module 2 — Non-person entity identification

| Lab | Title | Student task |
| --- | --- | --- |
| M2-L1 | Scheduled task running as a human account | Create `PXX-svc_backup` and retarget the backup task to it |
| M2-L2 | Rogue device artifact | Update the device list and write a configuration record |
| M2-L3 | Service account matrix | Populate service-account descriptions and build the matrix CSV |

## Module 3 — User authentication management

| Lab | Title | Student task |
| --- | --- | --- |
| M3-L1 | Password policy report missing | Export the policy report and save the evidence file |
| M3-L2 | Weak password policy | Raise minimum length, enable complexity, set a lockout threshold |
| M3-L3 | Must change password at next logon | Set the flag on `PXX-d.chen` and record it |

## Module 4 — Defaults and process authentication

| Lab | Title | Student task |
| --- | --- | --- |
| M4-L1 | Default credentials not addressed | Update the hardening standard and evidence it |
| M4-L2 | SNMP community string `public` | Write the device configuration record for the finding |
| M4-L3 | Hardcoded password in a script | Replace it with a vault reference and add the vault entry plus evidence |

Accounts are per pod: in Pod04 the objects are `P04-FrontDesk`, `P04-tom.davis`,
`P04-svc_backup`, `P04-d.chen`.
