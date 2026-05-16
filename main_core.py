import nmap
import socket
import os
import platform
import time
from scapy.all import ARP, Ether, srp
from tabulate import tabulate
from colorama import init, Fore, Style

# Terminal visual setup init
init(autoreset=True)

print(f"{Fore.CYAN}{Style.BRIGHT}🛡️ IoT Shield V3: Pure Automated Network Discovery Engine Active.")
current_host_os = platform.system()
print(f"{Fore.YELLOW}Initializing Deep Live Perimeters Sweep (ARP Protocol Mode)...\n" + "-"*85)

class RealTimeIoTScanner:
    def __init__(self):
        self.nm = nmap.PortScanner()
        self.critical_ports = "21,23,80,554,5555,8080"
        self.quarantine_registry = set()

    def get_active_subnet(self):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            host_ip = s.getsockname()[0]
            s.close()
            return ".".join(host_ip.split(".")[:-1]) + ".0/24"
        except Exception:
            return "192.168.1.0/24"

    # ----------------------------------------------------------------------
    # 📡 THE LIVE ARP DISCOVERY ENGINE (Fing App Jaisa Auto Detection)
    # ----------------------------------------------------------------------
    def discover_live_devices(self, subnet):
        print(f"{Fore.WHITE}📡 Broadcasting ARP Requests across Subnet: {Fore.MAGENTA}{subnet}")
        print(f"{Fore.YELLOW}Extracting hardware responses from active routers and peripheral nodes...")
        
        # Ether frame layer and ARP packet structure compilation
        arp_packet = ARP(pdst=subnet)
        ether_frame = Ether(dst="ff:ff:ff:ff:ff:ff")
        broadcast_payload = ether_frame / arp_packet
        
        # srp sends and receives network packets at Layer 2 (Bypasses macOS standard restrictions)
        answered_list = srp(broadcast_payload, timeout=3, verbose=False)[0]
        
        live_ips = []
        for sent, received in answered_list:
            live_ips.append(received.psrc)
            
        print(f"{Fore.GREEN}✅ SUCCESS: Found {len(live_ips)} LIVE devices active on your Wi-Fi network!")
        return live_ips
    def isolate_vulnerable_node(self, target_device_ip, exposed_port):
        print(f"{Fore.LIGHTMAGENTA_EX} raw detected IPs list:")
        if target_device_ip in self.quarantine_registry:
            return
        print(f"\n{Fore.RED}[🔒 FIREWALL ACTION] Isolating vulnerable node {target_device_ip} from local host communication.")
        rule = f"block drop in quick from {target_device_ip} to any"
        os.system(f'echo "{rule}" | sudo pfctl -a com.apple/iot_quarantine -f - 2>/dev/null')
        os.system("sudo pfctl -E 2>/dev/null && sudo pfctl -e 2>/dev/null")
        self.quarantine_registry.add(target_device_ip)

    # ----------------------------------------------------------------------
    # 🎯 TARGETED MULTI-NODE ANALYSIS ENGINE
    # ----------------------------------------------------------------------
    def start_automated_audit(self):
        subnet_range = self.get_active_subnet()
        
        # STEP 1: Pehle live devices ki dynamic list nikalna via Scapy
        active_network_devices = self.discover_live_devices(subnet_range)
        
        if not active_network_devices:
            print(f"{Fore.RED}❌ No active network devices responded. Ensure other phones are unlocked and connected.")
            return
        
        #active_network_devices = ["192.168.1.112"] for any device ip here 

        report_data_matrix = []

        # STEP 2: Ab sirf unhi specific IPs par targeted scan marna (Super Fast & Accurate)
        for host in active_network_devices:
            # Bypass host loopbacks self iterations
            if host in ["127.0.0.1", "localhost"] or host.endswith('.1'):
                continue # Skip router and own mac to keep clean logs

            print(f"{Fore.LIGHTBLUE_EX}🔍 Auditing Device Endpoints: {host}")
            
            # Targeted fast scanning over specific critical ports
            self.nm.scan(hosts=host, arguments="-Pn -sS -p 21,23,80,554,5555,8080")
            
            dev_name = "Smart Appliance / CCTV Camera"
            try:
                dev_name = self.nm[host].hostname() or "Connected Wireless Device"
            except Exception:
                pass
                
            threat_index = "LOW RISK"
            vulnerability_log = "Clean signature. No dangerous ports exposed."

            if host in self.nm.all_hosts() and 'tcp' in self.nm[host]:
                exposed_channels = self.nm[host]['tcp'].keys()

                if 23 in exposed_channels:
                    vulnerability_log = "CRITICAL: Exposed Telnet (Port 23) service enabled."
                    threat_index = "CRITICAL METRIC"
                    self.isolate_vulnerable_node(host, 23)
                elif 5555 in exposed_channels:
                    vulnerability_log = "CRITICAL: Unauthenticated ADB Shell debugger console open."
                    threat_index = "CRITICAL METRIC"
                    self.isolate_vulnerable_node(host, 5555)
                elif 21 in exposed_channels:
                    vulnerability_log = "HIGH: Unencrypted plain text FTP active."
                    threat_index = "HIGH RISK"
                    self.isolate_vulnerable_node(host, 21)
                elif 554 in exposed_channels:
                    vulnerability_log = "HIGH: RTSP Video stream broadcast exposed."
                    threat_index = "HIGH RISK"
                    self.isolate_vulnerable_node(host, 554)
                elif 80 in exposed_channels or 8080 in exposed_channels:
                    vulnerability_log = "MEDIUM: Plain HTTP Web management console open."
                    threat_index = "MEDIUM RISK"

            metric_color = Fore.GREEN
            if threat_index == "CRITICAL METRIC":
                metric_color = Fore.RED
            elif threat_index == "HIGH RISK":
                metric_color = Fore.YELLOW
            elif threat_index == "MEDIUM RISK":
                metric_color = Fore.CYAN

            report_data_matrix.append([
                host, dev_name[:25], f"{metric_color}{threat_index}{Style.RESET_ALL}", vulnerability_log
            ])

        # Final Grid Report Table
        print("\n" + "="*95)
        print(f"{Fore.LIGHTGREEN_EX}{Style.BRIGHT}📊 INDUSTRIAL EDGE SOAR MANAGEMENT ARCHITECTURE REPORT LOG")
        print("="*95)
        print(tabulate(report_data_matrix, headers=["IP Address Target", "Device Signature", "Threat Metric Status", "Vulnerability Remediations Action"], tablefmt="grid"))

if __name__ == "__main__":
    scanner = RealTimeIoTScanner()
    try:
        scanner.start_automated_audit()
    except PermissionError:
        print(f"\n{Fore.RED}❌ PRIVILEGE ERROR: ARP broadcasts require root access. Use: sudo python3 main_core.py")