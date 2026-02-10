"""VendorHunt Payload Core"""
import re,json,subprocess,os

class OUILookup:
    COMMON_OUIS={"00:50:56":"VMware","00:0C:29":"VMware","00:1A:A0":"Dell","DC:A6:32":"Raspberry Pi",
                 "B8:27:EB":"Raspberry Pi","3C:22:FB":"Apple","F0:18:98":"Apple","00:0D:93":"Apple",
                 "00:14:22":"Dell","3C:D9:2B":"HP","D8:9E:F3":"Samsung","7C:B0:C2":"Intel"}
    
    def lookup(self,mac):
        prefix=mac.upper().replace("-",":").replace(".",":")[:8]
        return self.COMMON_OUIS.get(prefix,"Unknown")
    
    def scan_network(self):
        try:
            result=subprocess.check_output(["arp","-a"],text=True)
            devices=[]
            for line in result.split("\n"):
                mac_match=re.search(r"([0-9a-fA-F]{2}[:-]){5}[0-9a-fA-F]{2}",line)
                ip_match=re.search(r"\((\d+\.\d+\.\d+\.\d+)\)",line)
                if mac_match and ip_match:
                    mac=mac_match.group()
                    devices.append({"ip":ip_match.group(1),"mac":mac,"vendor":self.lookup(mac)})
            return devices
        except: return []

class VendorHunter:
    TARGET_VENDORS={"IoT":["Espressif","Tuya","Shenzhen"],"Network":["Cisco","Netgear","TP-Link","Ubiquiti"],
                    "Mobile":["Apple","Samsung","Google","OnePlus"],"Computing":["Dell","HP","Lenovo","Intel"]}
    
    def categorize(self,devices):
        categorized={"IoT":[],"Network":[],"Mobile":[],"Computing":[],"Unknown":[]}
        for dev in devices:
            placed=False
            for cat,vendors in self.TARGET_VENDORS.items():
                if any(v.lower() in dev.get("vendor","").lower() for v in vendors):
                    categorized[cat].append(dev); placed=True; break
            if not placed: categorized["Unknown"].append(dev)
        return categorized
