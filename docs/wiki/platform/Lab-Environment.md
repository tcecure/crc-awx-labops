# Lab environment

Every student works on their **own pod**: a Windows Server 2022 member server, a
pfSense gateway and an isolated bridge. The shared domain controllers run
directory services only — **no student signs in to a DC**.

## What a pod contains

| Component | Name | Address | Student role |
| --- | --- | --- | --- |
| Session host | `PODXX-SRV` (Proxmox VMID `400 + pod_id`) | `10.50.XX.20/24` | Local administrator |
| Gateway | pfSense `PodXX-GW` | LAN `10.51.XX.1`, DMZ `10.52.XX.1` | Firewall admin (web UI) |
| Directory | `DC01` / `DC02` (`acs-p01.local`) | `10.50.1.10`, `10.50.1.11` | Delegated rights on `OU=PodXX` only |
| Evidence | `C:\CyberLab\PodXX\` on the session host | — | Read/write |

Build, patching and licensing steps are in
[POD-MEMBER-SERVERS.md](../../runbooks/POD-MEMBER-SERVERS.md).

## How a student gets in

1. Sign in to the portal, <https://my.digitalrcc.com>, and reveal the pod
   password under **Start Here** (the portal is the system of record for it).
2. Open Guacamole, <https://guac.01.digitalrcc.com>, and launch the `PODXX-SRV`
   connection. It points at `10.50.XX.20`, not at a DC.
3. Everything else — ADUC, pfSense at `http://10.51.XX.1`, the artifact folders —
   happens from inside that desktop.

## Why member servers

A local admin on a domain controller is effectively a domain admin, so on the old
shared-DC layout students could not be local administrators. That broke ADUC
(UAC), IA M2-L1 and IA M3-L2, and Windows caps a non-RDSH server at two
concurrent RDP sessions for all twenty pods. AD labs are unaffected: ADUC and the
`ActiveDirectory` module are LDAP clients and run against `acs-p01.local` from
the member server using the pod's existing OU delegation.

## Isolation

Pod networks are bridged per pod and reach the DCs through the Guacamole host
(`10.50.XX.1`). A pod cannot reach another pod. Pods have no outbound TCP/443,
so Windows Update and activation require the temporary maintenance NIC
(`scripts/pod-servers/maintenance-nic.sh`), attached and detached in the same
maintenance window.

## Known failure modes

| Symptom | Cause | Fix |
| --- | --- | --- |
| Guacamole connects to nothing; pod server does not answer ping or RDP | The student re-addressed the session host NIC during SC M2-L2 (the "DMZ web server at `10.52.XX.50`" is notional, there is no such host) | Restore `10.50.XX.20/24`, gateway `10.50.XX.1`, with the offline repair path — there is no WinRM when the NIC is wrong |
| `nltest /dsgetdc:acs-p01.local` returns `ERROR_NO_SUCH_DOMAIN` | DC-side return route to the pod networks is missing | `route -p add 10.50.0.0 mask 255.255.0.0 10.50.1.1 metric 1` on each DC |
| Student evidence verifies as missing although it exists | Evidence lives on the session host; the verifier reads the synced `HostState` | Run **Sync Pod Evidence**, then the family verify job |
