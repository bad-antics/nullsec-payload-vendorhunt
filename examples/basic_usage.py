from nullsec_payload_vendorhunt.core import OUILookup
o=OUILookup()
for mac in ["DC:A6:32:11:22:33","3C:22:FB:44:55:66","00:50:56:77:88:99"]:
    print(f"{mac}: {o.lookup(mac)}")
print(f"\nNetwork scan: {len(o.scan_network())} devices")
