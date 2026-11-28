# TVI Enterprise Network – IP Addressing Plan (Step 2)

Kurose & Ross references: §4.3.2 IPv4 addressing (CIDR, route aggregation, DHCP), §4.3.3 NAT, §4.3.4 IPv6, §6.4.4 VLANs.

## Address hierarchy

| Site | IPv4 summary | IPv6 summary | IGP | Users |
|---|---|---|---|---|
| HCMC | 10.10.0.0/16 | 2001:db8:100:1000::/52 | OSPF 10 / area 0 | 2,000+ |
| HANOI | 10.20.0.0/16 | 2001:db8:100:2000::/52 | OSPF 20 / area 0 | 1,500+ |
| DANANG | 10.30.0.0/16 | 2001:db8:100:3000::/52 | OSPF 30 / area 0 | 500+ |

Rule: 2nd octet = site, one /16 per site → one summary route per site in BGP. VLAN /64 = `2001:db8:100:<site><VLAN 3 digits>::/64`.

## HCMC VLANs

| VLAN | Name | IPv4 subnet | Gateway | Usable | Need | IPv6 prefix |
|---|---|---|---|---|---|---|
| 40 | VOICE | 10.10.0.0/21 | 10.10.0.1 | 2046 | 1600 | 2001:db8:100:1040::/64 |
| 15 | CORP_STAFF_A | 10.10.8.0/22 | 10.10.8.1 | 1022 | 850 | 2001:db8:100:1015::/64 |
| 16 | CORP_STAFF_B | 10.10.12.0/22 | 10.10.12.1 | 1022 | 850 | 2001:db8:100:1016::/64 |
| 50 | IOT | 10.10.16.0/22 | 10.10.16.1 | 1022 | 600 | 2001:db8:100:1050::/64 |
| 60 | GUEST | 10.10.20.0/22 | 10.10.20.1 | 1022 | 500 | 2001:db8:100:1060::/64 |
| 10 | EXEC_FINANCE | 10.10.24.0/23 | 10.10.24.1 | 510 | 300 | 2001:db8:100:1010::/64 |
| 70 | SERVERS | 10.10.26.0/23 | 10.10.26.1 | 510 | 250 | 2001:db8:100:1070::/64 |
| 80 | WLAN_AP | 10.10.28.0/24 | 10.10.28.1 | 254 | 150 | 2001:db8:100:1080::/64 |
| 99 | MANAGEMENT | 10.10.29.0/24 | 10.10.29.1 | 254 | 80 | 2001:db8:100:1099::/64 |
| 999 | BLACKHOLE | – | – | – | – | – |

## HANOI VLANs

| VLAN | Name | IPv4 subnet | Gateway | Usable | Need | IPv6 prefix |
|---|---|---|---|---|---|---|
| 40 | VOICE | 10.20.0.0/21 | 10.20.0.1 | 2046 | 1200 | 2001:db8:100:2040::/64 |
| 20 | RND_ENGINEERING | 10.20.8.0/22 | 10.20.8.1 | 1022 | 650 | 2001:db8:100:2020::/64 |
| 21 | RND_ENGINEERING_B | 10.20.12.0/22 | 10.20.12.1 | 1022 | 650 | 2001:db8:100:2021::/64 |
| 50 | IOT | 10.20.16.0/23 | 10.20.16.1 | 510 | 400 | 2001:db8:100:2050::/64 |
| 25 | AI_LAB | 10.20.18.0/23 | 10.20.18.1 | 510 | 300 | 2001:db8:100:2025::/64 |
| 60 | GUEST | 10.20.20.0/23 | 10.20.20.1 | 510 | 300 | 2001:db8:100:2060::/64 |
| 80 | WLAN_AP | 10.20.22.0/24 | 10.20.22.1 | 254 | 120 | 2001:db8:100:2080::/64 |
| 10 | EXEC_FINANCE | 10.20.23.0/25 | 10.20.23.1 | 126 | 60 | 2001:db8:100:2010::/64 |
| 99 | MANAGEMENT | 10.20.23.128/25 | 10.20.23.129 | 126 | 60 | 2001:db8:100:2099::/64 |
| 999 | BLACKHOLE | – | – | – | – | – |

## DANANG VLANs

| VLAN | Name | IPv4 subnet | Gateway | Usable | Need | IPv6 prefix |
|---|---|---|---|---|---|---|
| 50 | IOT_ZONE1 | 10.30.0.0/21 | 10.30.0.1 | 2046 | 1125 | 2001:db8:100:3050::/64 |
| 51 | IOT_ZONE2 | 10.30.8.0/21 | 10.30.8.1 | 2046 | 1125 | 2001:db8:100:3051::/64 |
| 52 | IOT_ZONE3 | 10.30.16.0/21 | 10.30.16.1 | 2046 | 1125 | 2001:db8:100:3052::/64 |
| 53 | IOT_ZONE4 | 10.30.24.0/21 | 10.30.24.1 | 2046 | 1125 | 2001:db8:100:3053::/64 |
| 54 | IOT_ZONE5 | 10.30.32.0/21 | 10.30.32.1 | 2046 | 1125 | 2001:db8:100:3054::/64 |
| 55 | IOT_ZONE6 | 10.30.40.0/21 | 10.30.40.1 | 2046 | 1125 | 2001:db8:100:3055::/64 |
| 56 | IOT_ZONE7 | 10.30.48.0/21 | 10.30.48.1 | 2046 | 1125 | 2001:db8:100:3056::/64 |
| 57 | IOT_ZONE8 | 10.30.56.0/21 | 10.30.56.1 | 2046 | 1125 | 2001:db8:100:3057::/64 |
| 30 | LOGISTICS_OPS | 10.30.64.0/22 | 10.30.64.1 | 1022 | 800 | 2001:db8:100:3030::/64 |
| 40 | VOICE | 10.30.68.0/23 | 10.30.68.1 | 510 | 300 | 2001:db8:100:3040::/64 |
| 60 | GUEST | 10.30.70.0/24 | 10.30.70.1 | 254 | 150 | 2001:db8:100:3060::/64 |
| 80 | WLAN_AP | 10.30.71.0/24 | 10.30.71.1 | 254 | 200 | 2001:db8:100:3080::/64 |
| 10 | EXEC_FINANCE | 10.30.72.0/25 | 10.30.72.1 | 126 | 40 | 2001:db8:100:3010::/64 |
| 99 | MANAGEMENT | 10.30.72.128/25 | 10.30.72.129 | 126 | 40 | 2001:db8:100:3099::/64 |
| 999 | BLACKHOLE | – | – | – | – | – |

## Reserved and global blocks

| Scope | IPv4 | IPv6 | Purpose |
|---|---|---|---|
| GLOBAL | 10.0.0.0/8 | 2001:db8:100::/48 | TVI internal supernet (2nd octet = site: 10 HCMC, 20 Hanoi, 30 Da Nang, 40-63 future sites) |
| GLOBAL | 10.254.0.0/24 |  | GRE tunnels between the three site routers (one /30 per tunnel) |
| GLOBAL | 203.0.113.0/24 |  | ISP-A (AS 64500): /30 links to each site (RFC 5737 documentation range) |
| GLOBAL | 192.0.2.1/32 |  | ISP-A Loopback0 - 'Internet' test address |
| HCMC | 10.10.30.0/23 | | Spare (small VLANs) |
| HCMC | 10.10.32.0/19 | | User growth to 2030 |
| HCMC | 10.10.64.0/18 | | Future growth |
| HCMC | 10.10.128.0/18 | | Future |
| HCMC | 10.10.255.0/24 | | Infrastructure: loopbacks + P2P links |
| HANOI | 10.20.24.0/21 | | Spare (small VLANs) |
| HANOI | 10.20.32.0/19 | | User growth to 2030 |
| HANOI | 10.20.64.0/18 | | Future growth |
| HANOI | 10.20.255.0/24 | | Infrastructure: loopbacks + P2P links |
| DANANG | 10.30.73.0/24 | | Spare (small VLANs) |
| DANANG | 10.30.128.0/18 | | IoT growth to 2030 |
| DANANG | 10.30.255.0/24 | | Infrastructure: loopbacks + P2P links |

## Loopbacks (management)

| Device | Loopback0 / mgmt IPv4 | IPv6 |
|---|---|---|
| HCMC-EDGE-RTR01 | 10.10.255.1 | 2001:db8:100:1f00::1 |
| HCMC-CORE-SW01 | 10.10.255.2 | 2001:db8:100:1f00::2 |
| HCMC-DIST-SW01 | 10.10.255.3 | 2001:db8:100:1f00::3 |
| HCMC-DIST-SW02 | 10.10.255.4 | 2001:db8:100:1f00::4 |
| HCMC-ACC-SW01 | 10.10.29.11 (VLAN 99) | 2001:db8:100:1099::11 |
| HCMC-ACC-SW02 | 10.10.29.12 (VLAN 99) | 2001:db8:100:1099::12 |
| HANOI-RND-RTR01 | 10.20.255.1 | 2001:db8:100:2f00::1 |
| HANOI-RND-SW01 | 10.20.255.2 | 2001:db8:100:2f00::2 |
| HANOI-RND-SW02 | 10.20.255.3 | 2001:db8:100:2f00::3 |
| DANANG-LOG-RTR01 | 10.30.255.1 | 2001:db8:100:3f00::1 |
| DANANG-LOG-SW01 | 10.30.255.2 | 2001:db8:100:3f00::2 |
| ISP-A-RTR01 | 192.0.2.1 | - |

## Point-to-point and WAN links

| A | IP A | B | IP B | Subnet | Function |
|---|---|---|---|---|---|
| HCMC-EDGE-RTR01 Gi0/0 | 203.0.113.2 | ISP-A-RTR01 Gi0/0 | 203.0.113.1 | 203.0.113.0/30 | eBGP 65001-64500 (demarc) |
| HANOI-RND-RTR01 Gi0/0 | 203.0.113.6 | ISP-A-RTR01 Gi0/1 | 203.0.113.5 | 203.0.113.4/30 | eBGP 65002-64500 (demarc) |
| DANANG-LOG-RTR01 Gi0/0 | 203.0.113.10 | ISP-A-RTR01 Gi0/2 | 203.0.113.9 | 203.0.113.8/30 | eBGP 65003-64500 (demarc) |
| HCMC-EDGE-RTR01 Gi0/1 | 10.10.255.65 | HCMC-CORE-SW01 Gi1/0/1 | 10.10.255.66 | 10.10.255.64/30 | Routed, OSPF 10 |
| HCMC-CORE-SW01 Po11 (Gi1/0/2-3) | 10.10.255.69 | HCMC-DIST-SW01 Po11 (Gi1/0/1-2) | 10.10.255.70 | 10.10.255.68/30 | Routed LACP, OSPF 10 |
| HCMC-CORE-SW01 Po12 (Gi1/0/4-5) | 10.10.255.73 | HCMC-DIST-SW02 Po12 (Gi1/0/1-2) | 10.10.255.74 | 10.10.255.72/30 | Routed LACP, OSPF 10 |
| HCMC-DIST-SW01 Po1 (Gi1/0/3-4) |  | HCMC-DIST-SW02 Po1 (Gi1/0/3-4) |  |  | L2 802.1Q trunk, LACP |
| HCMC-DIST-SW01 Gi1/0/5 |  | HCMC-ACC-SW01 Gi0/1 |  |  | L2 802.1Q trunk |
| HCMC-DIST-SW02 Gi1/0/5 |  | HCMC-ACC-SW01 Gi0/2 |  |  | L2 802.1Q trunk (STP alt.) |
| HCMC-DIST-SW01 Gi1/0/6 |  | HCMC-ACC-SW02 Gi0/1 |  |  | L2 802.1Q trunk |
| HCMC-DIST-SW02 Gi1/0/6 |  | HCMC-ACC-SW02 Gi0/2 |  |  | L2 802.1Q trunk (STP alt.) |
| HANOI-RND-RTR01 Gi0/1 | 10.20.255.65 | HANOI-RND-SW01 Gi1/0/1 | 10.20.255.66 | 10.20.255.64/30 | Routed, OSPF 20 |
| HANOI-RND-RTR01 Gi0/2 | 10.20.255.69 | HANOI-RND-SW02 Gi1/0/1 | 10.20.255.70 | 10.20.255.68/30 | Routed, OSPF 20 |
| HANOI-RND-SW01 Po1 (Gi1/0/2-3) |  | HANOI-RND-SW02 Po1 (Gi1/0/2-3) |  |  | L2 802.1Q trunk, LACP |
| DANANG-LOG-RTR01 Gi0/1 | 10.30.255.65 | DANANG-LOG-SW01 Gi1/0/1 | 10.30.255.66 | 10.30.255.64/30 | Routed, OSPF 30 |

## Overlay tunnels

| Tunnel | A | B | Subnet | IPv6 |
|---|---|---|---|---|
| Tunnel12 | HCMC-EDGE-RTR01 10.254.0.1 | HANOI-RND-RTR01 10.254.0.2 | 10.254.0.0/30 | 2001:db8:100:12::/64 |
| Tunnel13 | HCMC-EDGE-RTR01 10.254.0.5 | DANANG-LOG-RTR01 10.254.0.6 | 10.254.0.4/30 | 2001:db8:100:13::/64 |
| Tunnel23 | HANOI-RND-RTR01 10.254.0.9 | DANANG-LOG-RTR01 10.254.0.10 | 10.254.0.8/30 | 2001:db8:100:23::/64 |
