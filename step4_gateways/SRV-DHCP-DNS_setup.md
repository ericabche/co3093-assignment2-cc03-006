# SRV-DHCP-DNS (Server-PT) in Packet Tracer

## 1. Desktop > IP Configuration (static)

IP 10.10.26.10 · Mask 255.255.254.0 · Gateway 10.10.26.1 · DNS 10.10.26.10

## 2. Services > DHCP: one pool per VLAN that has a test PC

Edit `serverPool` into the first row and click *Add* for the rest. Pools for other VLANs are optional (see the IP plan).

| Pool name | Default gateway | DNS server | Start IP | Subnet mask | Max users |
|---|---|---|---|---|---|
| DANANG_30 | 10.30.64.1 | 10.10.26.10 | 10.30.64.21 | 255.255.252.0 | 1000 |
| DANANG_50 | 10.30.0.1 | 10.10.26.10 | 10.30.0.21 | 255.255.248.0 | 1000 |
| DANANG_60 | 10.30.70.1 | 10.10.26.10 | 10.30.70.21 | 255.255.255.0 | 233 |
| HANOI_20 | 10.20.8.1 | 10.10.26.10 | 10.20.8.21 | 255.255.252.0 | 1000 |
| HANOI_60 | 10.20.20.1 | 10.10.26.10 | 10.20.20.21 | 255.255.254.0 | 489 |
| HCMC_10 | 10.10.24.1 | 10.10.26.10 | 10.10.24.21 | 255.255.254.0 | 489 |
| HCMC_15 | 10.10.8.1 | 10.10.26.10 | 10.10.8.21 | 255.255.252.0 | 1000 |
| HCMC_60 | 10.10.20.1 | 10.10.26.10 | 10.10.20.21 | 255.255.252.0 | 1000 |

The server picks the pool whose subnet matches the relay address (the gateway's `ip helper-address`).

## 3. Services > DNS: A records (zone tvi.lab)

| Name | Address |
|---|---|
| hcmc-edge-rtr01.tvi.lab | 10.10.255.1 |
| hcmc-core-sw01.tvi.lab | 10.10.255.2 |
| hcmc-dist-sw01.tvi.lab | 10.10.255.3 |
| hcmc-dist-sw02.tvi.lab | 10.10.255.4 |
| hcmc-acc-sw01.tvi.lab | 10.10.29.11 |
| hcmc-acc-sw02.tvi.lab | 10.10.29.12 |
| hanoi-rnd-rtr01.tvi.lab | 10.20.255.1 |
| hanoi-rnd-sw01.tvi.lab | 10.20.255.2 |
| hanoi-rnd-sw02.tvi.lab | 10.20.255.3 |
| danang-log-rtr01.tvi.lab | 10.30.255.1 |
| danang-log-sw01.tvi.lab | 10.30.255.2 |

## 4. Services > TFTP: On (used for the Step 9 backups)

