"""TVI Step 9 - auto_provision.py (the assignment's starter code, Option A).

Every change from the starter code is marked with  # CHANGED:
Curriculum: K&R 5.7 Network management (a managing host configures the managed devices).

Run on real or emulated switches:   python3 auto_provision.py
Run for Packet Tracer:              python3 auto_provision.py --packet-tracer
Packet Tracer devices cannot be reached over SSH from a real computer, so this mode
writes the same commands to a file per switch, which we paste into the switch.
"""
import os
import re
import sys
import yaml
import logging
from datetime import datetime
from getpass import getpass
from netmiko import ConnectHandler, NetmikoTimeoutException, NetmikoAuthenticationException

# CHANGED: create the folders BEFORE logging starts (the starter crashed if logs/ was missing)
os.makedirs('backups', exist_ok=True)
os.makedirs('logs', exist_ok=True)

# 1. Setup Logging
logging.basicConfig(
    filename='logs/automation.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# 2. Configuration Commands Payload
CONFIG_COMMANDS = [
    'aaa new-model',                            # CHANGED: AAA and Syslog added (requirement)
    'aaa authentication login default local',
    'ntp server 10.10.26.10',                   # CHANGED: our server instead of 10.10.10.50
    'logging host 10.10.26.10',
]
BANNER = 'Unauthorized access to TVI Corporate Infrastructure is prohibited.'  # CHANGED: banner on its own
VLANS = {10: 'EXEC_FINANCE', 20: 'RND_ENGINEERING', 30: 'LOGISTICS_OPS', 99: 'MANAGEMENT'}
TFTP_SERVER = '10.10.26.10'                     # CHANGED: Packet Tracer backups go to our server


def load_inventory(filepath='inventory.yaml'):
    with open(filepath, 'r') as f:
        return yaml.safe_load(f)['devices']


def timestamp():
    # CHANGED: ISO 8601 timestamp, for example 20261128T001500
    return datetime.now().strftime("%Y%m%dT%H%M%S")


def backup(net_connect, hostname, when):
    # CHANGED: save running-config AND 'show ip interface brief', before and after the change
    filename = f"backups/{hostname}_{timestamp()}_{when}_backup.cfg"
    with open(filename, 'w') as f:
        f.write(net_connect.send_command('show running-config'))
        f.write('\n\n! show ip interface brief\n' + net_connect.send_command('show ip interface brief'))
    print(f" [+] Backup saved to {filename}")


def missing_commands(net_connect):
    # CHANGED: idempotency - only send what the switch does not have yet
    running = net_connect.send_command('show running-config')
    vlans = net_connect.send_command('show vlan brief')
    commands = [c for c in CONFIG_COMMANDS if c not in running]
    if BANNER not in running:
        commands.append(f'banner motd %{BANNER}%')   # CHANGED: % instead of ^C
    for vlan_id, name in VLANS.items():
        if not re.search(rf'^{vlan_id}\s+{name}\s', vlans, re.MULTILINE):
            commands += [f'vlan {vlan_id}', f'name {name}']
    return commands


def write_for_packet_tracer(dev):
    # CHANGED: Packet Tracer mode - write the commands instead of sending them.
    # The two lines after 'copy' answer the switch's questions (server, file name).
    hostname, ts = dev['hostname'], timestamp()
    # CHANGED: no long 'show' output here - in Packet Tracer its '--More--' eats the next pasted line
    lines = ['enable',
             'copy running-config tftp:', TFTP_SERVER, f'{hostname}_{ts}_before_backup.cfg',
             'configure terminal'] + CONFIG_COMMANDS + [f'banner motd %{BANNER}%']
    for vlan_id, name in VLANS.items():
        lines += [f'vlan {vlan_id}', f'name {name}']
    lines += ['end', 'write memory',
              'copy running-config tftp:', TFTP_SERVER, f'{hostname}_{ts}_after_backup.cfg']
    filename = f"backups/{hostname}_{ts}_change.txt"
    with open(filename, 'w') as f:
        f.write('\n'.join(lines) + '\n')
    print(f" [+] Commands saved to {filename} - paste them into {hostname}")
    logging.info(f"Packet Tracer file written for {hostname}: {filename}")


def run_automation():
    devices = load_inventory()

    if '--packet-tracer' in sys.argv:          # CHANGED: Packet Tracer mode
        for dev in devices:
            write_for_packet_tracer(dev)
        return

    # CHANGED: credentials from environment variables, otherwise asked once (never stored)
    username = os.environ.get('TVI_USER') or input("Enter SSH Username: ")
    password = os.environ.get('TVI_PASS') or getpass("Enter SSH Password: ")

    for dev in devices:
        device_params = {
            'device_type': dev['device_type'],
            'host': dev['ip'],
            'port': dev.get('port', 22),        # CHANGED: SSH port from the inventory
            'username': username,
            'password': password,
            'timeout': 10,
        }
        hostname = dev['hostname']
        print(f"\n[*] Connecting to {hostname} ({dev['ip']})...")

        try:
            net_connect = ConnectHandler(**device_params)
            net_connect.enable()

            # --- TASK 1: Backup Configuration (before) ---
            backup(net_connect, hostname, 'before')

            # --- TASK 2: Push Configurations (only what is missing) ---
            commands = missing_commands(net_connect)
            if commands:
                print(" [+] Deploying baseline configuration and VLANs...")
                output = net_connect.send_config_set(commands, cmd_verify=False)
                logging.info(f"Successfully configured {hostname}:\n{output}")
            else:
                print(" [=] Already up to date, nothing to send")
                logging.info(f"{hostname} already up to date")

            # --- TASK 3: Save Running Config to Startup + backup (after) ---
            net_connect.save_config()                # CHANGED: Netmiko's own 'write memory'
            print(" [+] Saved startup configuration.")
            backup(net_connect, hostname, 'after')

            net_connect.disconnect()

        except NetmikoTimeoutException:
            msg = f"[-] Connection timed out for {hostname} ({dev['ip']})"
            print(msg)
            logging.error(msg)
        except NetmikoAuthenticationException:
            msg = f"[-] Authentication failed for {hostname} ({dev['ip']})"
            print(msg)
            logging.error(msg)
        except Exception as e:
            msg = f"[-] Unexpected error on {hostname}: {str(e)}"
            print(msg)
            logging.error(msg)


if __name__ == "__main__":
    run_automation()