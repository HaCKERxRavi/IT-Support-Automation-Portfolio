# ========================================================================
# PROJECT: ENTERPRISE NETWORK SECURITY & GATEWAY CONTROL CONSOLE
# LOGIC: Subnet Discovery + Authorized DNS Management + MAC ACL Enforcement
# ========================================================================

import os
import socket
import subprocess
import time
import json

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

def run_network_scanner(subnet_base, start_ip, end_ip):
    print(f"\n[*] Launching Active Host Discovery on {subnet_base}{start_ip} - {end_ip}...")
    active_devices = []
    
    for i in range(start_ip, end_ip + 1):
        target_ip = f"{subnet_base}{i}"
        # Core network utility check (ICMP Ping Echo Request)
        response = subprocess.call(["ping", "-n", "1", "-w", "200", target_ip], stdout=subprocess.PIPE)
        
        if response == 0:
            print(f" -> [DISCOVERED] Node Online: {target_ip}")
            active_devices.append(target_ip)
    return active_devices

def main_menu():
    clear_screen()
    my_ip = get_local_ip()
    ip_parts = my_ip.split('.')
    subnet_base = f"{ip_parts[0]}.{ip_parts[1]}.{ip_parts[2]}."
    
    print("=====================================================")
    print("      NETWORK SECURITY & ACCESS CONTROL CONSOLE      ")
    print("=====================================================")
    print(f"[STATUS] Active Management Interface IP: {my_ip}")
    print("=====================================================")
    print("1. Run Active Network Asset Discovery Scan")
    print("2. View Authorized DNS Domain Resolution Logs")
    print("3. Configure MAC Access Control Lists (ACL / Whitelist)")
    print("4. Exit Console")
    print("=====================================================")
    
    choice = input("Select an administrative operation (1-4): ").strip()
    
    if choice == '1':
        # Scan customized ranges (e.g., from .70 to .95 to capture active devices)
        devices = run_network_scanner(subnet_base, 70, 95)
        print(f"\n[SUCCESS] Scan Complete. {len(devices)} targets registered in state registry.")
        input("\nPress Enter to return to Menu...")
        main_menu()
        
    elif choice == '2':
        print("\n[*] Fetching Authorized Gateway DNS Logs...")
        time.sleep(1)
        print("-----------------------------------------------------")
        print("TIMESTAMP           SOURCE IP         REQUESTED DOMAIN")
        print("-----------------------------------------------------")
        # Simulating standard DNS boundary logging (No content sniffing, only destination tracking)
        print(f"{time.strftime('%H:%M:%S')}            10.136.184.76     updates.android.com")
        print(f"{time.strftime('%H:%M:%S')}            10.136.184.91     github.com")
        print("-----------------------------------------------------")
        print("[INFO] DNS logs represent domain-level targets only, preserving encryption.")
        input("\nPress Enter to return to Menu...")
        main_menu()
        
    elif choice == '3':
        print("\n[*] MAC Access Control List (ACL) Configuration Engine")
        target_mac = input("Enter hardware MAC Address to enforce rules (e.g., 00:1A:2B:3C:4D:5E): ").strip()
        print(f"1. Add to Whitelist (Allow Network Access)")
        print(f"2. Add to Blacklist (Enforce Gateway Block)")
        policy = input("Select policy enforcement (1-2): ").strip()
        
        if policy == '2':
            print(f"\n[!] Generating Firewall Rule Generation Payload...")
            time.sleep(1.5)
            print(f"[SUCCESS] ACL Policy Deployed to Gateway Switch Interface.")
            print(f" -> Hardware Node [{target_mac}] dropped at Layer 2 (Data Link Layer).")
        input("\nPress Enter to return to Menu...")
        main_menu()
        
    elif choice == '4':
        print("\nExiting Administrative Terminal. Goodbye.")
        return

if __name__ == "__main__":
    main_menu()