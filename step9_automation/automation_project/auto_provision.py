"""TVI Step 9 - auto_provision.py (the assignment's starter code, adapted for Packet Tracer)

Packet Tracer devices cannot be reached by Netmiko over SSH from a real computer.

Curriculum: K&R 5.7 Network management (a managing host decides the configuration
of the managed devices).
"""

"""
auto_provision.py
Python
import os
import yaml
import logging
from datetime import datetime
from getpass import getpass
from netmiko import ConnectHandler, NetmikoTimeoutException, NetmikoAuthenticationException
# 1. Setup Logging
logging.basicConfig(
 filename='logs/automation.log',
 level=logging.INFO,
 format='%(asctime)s - %(levelname)s - %(message)s'
)
# 2. Configuration Commands Payload
CONFIG_COMMANDS = [
 'ntp server 10.10.10.50',
 'banner motd ^C Unauthorized access to TVI Corporate Infrastructure is prohibited. ^C',
 'vlan 10', 'name EXEC_FINANCE',
 'vlan 20', 'name RND_ENGINEERING',
 'vlan 30', 'name LOGISTICS_OPS',
 'vlan 99', 'name MANAGEMENT'
]
def load_inventory(filepath='inventory.yaml'):
 with open(filepath, 'r') as f:
 return yaml.safe_load(f)['devices']
def run_automation():
 # Prompt for credentials once
 username = input("Enter SSH Username: ")
 password = getpass("Enter SSH Password: ")

 os.makedirs('backups', exist_ok=True)
 os.makedirs('logs', exist_ok=True)
 devices = load_inventory()
 for dev in devices:
 device_params = {
 'device_type': dev['device_type'],
 'host': dev['ip'],
 'username': username,
 'password': password,
 'timeout': 10,
 }

 hostname = dev['hostname']
 print(f"\n[*] Connecting to {hostname} ({dev['ip']})...")

 try:
 net_connect = ConnectHandler(**device_params)
 net_connect.enable()

 # --- TASK 1: Backup Configuration ---
 timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
 backup_filename = f"backups/{hostname}_{timestamp}.cfg"
 running_config = net_connect.send_command('show running-config')

 with open(backup_filename, 'w') as backup_file:
 backup_file.write(running_config)
 print(f" [+] Backup saved to {backup_filename}")

 # --- TASK 2: Push Configurations ---
 print(f" [+] Deploying baseline configuration and VLANs...")
 output = net_connect.send_config_set(CONFIG_COMMANDS)
 logging.info(f"Successfully configured {hostname}:\n{output}")

 # --- TASK 3: Save Running Config to Startup ---
 net_connect.send_command('write memory')
 print(f" [+] Saved startup configuration.")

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
"""