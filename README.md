# TVI network – Packet Tracer 9.0.1 (simple version)

Approved to make it in Packet Tracer and do a simple solution.
Topology: `TVI_Topology.drawio`, page 2. Addresses: `TVI_IP_Addressing_Plan.xlsx`.

## Build it in 5 steps

1. **Place the devices** :
   ISR **2911** for the 3 edge routers and ISP-A, Catalyst **3650-24PS** for CORE/DIST/Hanoi/Da Nang
   switches, **2960-24TT** for the HQ access switches, PCs and one Server-PT.
   ⚠ A 3650 in Packet Tracer has **no power supply**: drag `AC-POWER-SUPPLY` into it in the *Physical* tab first.
2. **Cable** them as on page 2 (copper straight-through; the interface names are on every link).
3. **Paste the configs**: open each device's CLI and paste `ALL_IN_ONE/<device>.txt`.
   (The same commands are also split by step in `step3_…` to `step8_…` if you want to build step by step.)
4. **Server** `SRV-DHCP-DNS`: follow `server/SRV-DHCP-DNS_setup.md` (static IP, 8 DHCP pools, DNS, TFTP on).
5. **PCs**: *Desktop → IP Configuration → DHCP*. AUTOMATION-01 is static: 10.10.29.100/24, gateway 10.10.29.1.

Wait about 1 minute after pasting (STP, OSPF and BGP need time to converge).

## What each step does (and where it is in the curriculum)

| Step | Folder | In one sentence | Curriculum |
|---|---|---|---|
| 3 | `step3_layer2` | VLANs, 802.1Q trunks, LACP EtherChannel, Rapid STP with a chosen root | K&R 6.4.4, slides 6-73 to 6-78 (STP/LACP not in K&R) |
| 4 | `step4_gateways` | One gateway per VLAN; HSRP shares IP .1 between two switches; DHCP relay to the HQ server | K&R 6.4.4 (routing between VLANs), 4.3.2 (DHCP), CO3094 Lab 2 |
| 5 | `step5_ospf` | OSPF inside each site; Loopback0 on every router/L3 switch | K&R 5.2.1, 5.3; course reference lab |
| 6 | `step6_wan_bgp` | ISP link + default route, GRE tunnels between the 3 sites, eBGP to the ISP, iBGP between sites, one summary route per site | K&R 5.4, 4.3.2 (slide 4-59) |
| 7 | `step7_security` | NAT overload, Guest = Internet only, DHCP snooping + DAI | K&R 4.3.3, 8.9.1, 6.4.1; NAT reference lab |
| 8 | `step8_qos` | Voice (EF) goes first on the WAN | K&R 4.3.1, 4.2.5 |
| 9 | `step9_automation` | Python writes the config files (Infrastructure-as-Code) | K&R 5.7 |
| + | `optional_ipv6`, `optional_ipsec` | IPv6 dual-stack inside the sites; encrypt the tunnels | K&R 4.3.4, 8.7 |

Why iBGP needs no extra tricks: the three tunnels form a **full mesh**, so every site talks
directly to the others (K&R 5.4.2). The ISP also hears our 10.x routes, but our routers ignore
them when they come back, because the AS-PATH already contains our own AS 65000 (loop prevention, K&R 5.4).

## Step 9 – automation

Packet Tracer devices cannot be reached by Netmiko from a real computer, so the starter code
was changed to **generate** the commands instead of sending them:

1. Paste `ssh_bootstrap.txt` on each switch once (creates the user for AAA and enables SSH).
2. On your own computer: `pip install pyyaml`, then `python3 generate_configs.py`.
3. Paste each `generated/<switch>.txt` into that switch (privileged EXEC `#`).
   It backs up to TFTP **before**, applies baseline + VLANs 10/20/30/99, then backs up **after**.
4. Show in the demo: the backups on the server (*Services → TFTP*), `logs/automation.log`, `show vlan brief`.

Requirement check: external inventory (`inventory.yaml`) ✓ · no passwords in code ✓ ·
baseline AAA/NTP/Syslog/banner + VLANs from `payload.yaml` ✓ · timestamped `_backup.cfg` before and after ✓ ·
logging ✓ · one bad device does not stop the rest ✓ · running it twice is safe (the same IOS commands change nothing) ✓.

## Tests for the report and the 15-minute demo

| Test | Command / action | Expected |
|---|---|---|
| DHCP across sites | PC-RND-01: `ipconfig` | 10.20.8.21, gateway 10.20.8.1 |
| VLAN / trunk / LACP | `show vlan brief`, `show interfaces trunk`, `show etherchannel summary` | VLANs present, trunks up, `Po1(SU)`, `Po11(RU)` |
| STP root | `show spanning-tree vlan 10` on DIST-SW01 | "This bridge is the root" |
| HSRP | `show standby brief` | Active/Standby as in the IP plan |
| OSPF | `show ip ospf neighbor`, `show ip route ospf` | Neighbours `FULL`, all loopbacks in the table |
| BGP | `show ip bgp summary`, `show ip bgp` | 3 neighbours up; 10.10/16, 10.20/16, 10.30/16 |
| End-to-end | PC-EXEC-01: `tracert 10.20.8.21` | Path goes through Tunnel12 (10.254.0.2) |
| Internet + NAT | PC-EXEC-01: `ping 192.0.2.1`, then `show ip nat translations` on HCMC-EDGE-RTR01 | Reply; translation to 203.0.113.2 |
| Guest isolation | PC-GUEST-01: `ping 10.10.24.21` and `ping 192.0.2.1` | First **fails**, second works |
| **Failover** | PC-EXEC-01: `ping -t 10.20.255.1`; on HCMC-CORE-SW01 `interface Port-channel11` → `shutdown` | A few timeouts, then replies again (via DIST-SW02) |
| QoS | Simulation mode → *Add Complex PDU*, UDP dst port 16384, then `show policy-map interface GigabitEthernet0/0` | VOICE class counters go up |

If Packet Tracer rejects a line (for example `priority percent 30` or `ip arp inspection`),
skip it and write that in the report because Packet Tracer has limits.
