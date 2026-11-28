# TVI network – CO3093 Assignment 2 (CC03, Group 06)

Large enterprise network for TechViet Innovations (HQ Ho Chi Minh City, R&D Hanoi, logistics Da Nang),
built in **Cisco Packet Tracer 9.0.1**. The instructor approved Packet Tracer and asked for a simple solution.

## Folders

| Folder | What is in it |
|---|---|
| `step1_topology` | Topology diagram (`TVI_Topology.drawio`; page 1 logical, page 2 the Packet Tracer lab with interfaces) |
| `step2_ip_plan` | IP addressing plan (`TVI_IP_Addressing_Plan.xlsx`, same content in `IP_PLAN.md`) |
| `step3_layer2` … `step8_qos` | The commands for each step, one `.txt` file per device, and the Packet Tracer file after that step (`TVI_stepN.pkt`) |
| `step4_gateways/SRV-DHCP-DNS_setup.md` | How the central DHCP/DNS/TFTP server is set up |
| `step9_automation/automation_project` | Python automation (starter code, Option A) |
| `docs/screenshots/stepN` | Verification screenshots used in the report |

## What each step does (and where it is in the curriculum)

| Step | Folder | In one sentence | Curriculum |
|---|---|---|---|
| 3 | `step3_layer2` | VLANs, 802.1Q trunks, LACP EtherChannel, Rapid STP with a chosen root | K&R 6.4.4, slides 6-73 to 6-78 |
| 4 | `step4_gateways` | One gateway per VLAN; HSRP shares IP .1 between two switches; DHCP relay to the HQ server | K&R 6.4.4, 4.3.2 (DHCP), CO3094 Lab 2 |
| 5 | `step5_ospf` | OSPF inside each site, Loopback0 on every router/L3 switch, IPv6 addresses + OSPFv3 (dual-stack) | K&R 5.3, 4.3.4 |
| 6 | `step6_wan_bgp` | ISP link + default route, GRE tunnels between the 3 sites, one private AS per site (65001–65003), eBGP to the ISP and between sites, one summary route per site | K&R 5.4, 4.3.2 (slide 4-59) |
| 7 | `step7_security` | NAT overload, Guest = Internet only, IoT = servers + Internet only, DHCP snooping + DAI, SSH only | K&R 4.3.3, 8.9.1, 6.4.1 |
| 8 | `step8_qos` | Voice (EF) goes first, video (AF31) second on the WAN | K&R 4.2.5, 4.3.1 |
| 9 | `step9_automation` | Python pushes the baseline and VLANs and backs up before/after | K&R 5.7 |

Why one AS per site: each site is its own private AS (65001 HCMC, 65002 Hanoi, 65003 Da Nang), so every
BGP session is eBGP (K&R 5.4). The routes between the sites are learned directly over the tunnels
(AS-path `6500x`). The ISP (AS 64500) also passes them on, but that path is longer (`64500 6500x`),
so BGP picks the tunnel (shortest AS-path, K&R 5.4.3).

## Build it from scratch

1. Place the devices: ISR 2911 (3 edge routers + ISP-A), Catalyst 3650-24PS (CORE, DIST, Hanoi and Da Nang
   switches), 2960-24TT (HQ access switches), PCs and one Server-PT.
   A 3650 in Packet Tracer has no power supply: drag `AC-POWER-SUPPLY` into it in the *Physical* tab first.
2. Cable them as on page 2 of the topology.
3. Paste the `.txt` files step by step (`step3_layer2` → `step8_qos`) into each device's CLI.
   The `admin` password in `step7_security` is the placeholder `CHANGE-ME`; change it before you paste.
4. Set up the server with `step4_gateways/SRV-DHCP-DNS_setup.md`.
5. PCs: *Desktop → IP Configuration → DHCP*. AUTOMATION-01 is static: 10.10.29.100/24, gateway 10.10.29.1.

After opening a `.pkt` file, press *Fast Forward Time* a few times (STP, OSPF and BGP need about a minute).

## Step 9 – automation

```
step9_automation/automation_project/
├── inventory.yaml      ← switches, IPs, device type, SSH port (no passwords)
├── auto_provision.py   ← the starter code, changes marked with # CHANGED:
├── backups/
└── logs/
```

`pip install netmiko pyyaml`, then in `automation_project/`:

- **Real or emulated switches:** `python3 auto_provision.py`. Asks for the SSH user and password
  (or reads `TVI_USER` / `TVI_PASS`), backs up before and after, sends only the missing lines
  (idempotent) and logs errors to `logs/automation.log`.
- **Packet Tracer:** `python3 auto_provision.py --packet-tracer`. Packet Tracer cannot be reached over SSH
  from a real computer, so the script writes `backups/<switch>_<timestamp>_change.txt`.
  Paste it into the switch: it backs up to the TFTP server before and after the change.

## Tests (screenshots in `docs/screenshots`)

| Step | Test | Command | Expected |
|---|---|---|---|
| 4 | HSRP | `show standby brief` on DIST-SW01/02 | Active/Standby split per VLAN |
| 4 | Gateway failover | PC-STAFF-01 `ping -t 10.10.8.1`, `shutdown` on DIST-SW01 `interface vlan 15` | DIST-SW02 goes Standby → Active |
| 5 | OSPF / OSPFv3 | `show ip ospf neighbor`, `show ipv6 ospf neighbor`, `show ip route ospf` | Neighbours `FULL`, all HCMC subnets learned |
| 6 | BGP | `show ip bgp summary`, `show ip route bgp` on HCMC-EDGE-RTR01 | 3 neighbours up; 10.20/16 and 10.30/16 via the tunnels |
| 6 | DHCP over the WAN | PC-RND-01 `ipconfig` | Address from 10.20.8.0/22 from the server in HCMC |
| 6 | End-to-end | PC-STAFF-01 `tracert <PC-RND-01>` | Path goes through 10.254.0.2 (Tunnel12) |
| 7 | NAT | PC-STAFF-01 `ping 192.0.2.1`, then `show ip nat translations` on HCMC-EDGE-RTR01 | Reply; translated to 203.0.113.2 |
| 7 | Guest / IoT isolation | PC-GUEST-01 and IOT-SCANNER-01 `ping` | Internet (and servers for IoT) work, other internal networks blocked |
| 7 | DHCP snooping | `show ip dhcp snooping` on HCMC-ACC-SW01 | Only the uplinks are trusted |
| 8 | QoS | `show policy-map` on HCMC-EDGE-RTR01 | VOICE priority 30 %, VIDEO 20 % |
