import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from nullsec_payload_vendorhunt.core import OUILookup,VendorHunter

class TestOUI(unittest.TestCase):
    def test_lookup(self):
        o=OUILookup()
        self.assertEqual(o.lookup("DC:A6:32:AA:BB:CC"),"Raspberry Pi")
        self.assertEqual(o.lookup("3C:22:FB:11:22:33"),"Apple")
    def test_unknown(self):
        o=OUILookup()
        self.assertEqual(o.lookup("FF:FF:FF:FF:FF:FF"),"Unknown")

if __name__=="__main__": unittest.main()
