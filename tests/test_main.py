import unittest
from main import audit
class Tests(unittest.TestCase):
 def test_valid(self):
  r=audit("#EXTM3U\n#EXT-X-TARGETDURATION:6\n#EXTINF:5.5,\na.ts\n#EXT-X-ENDLIST")
  self.assertEqual(r["segment_count"],1);self.assertEqual(r["issues"],[])
 def test_missing_uri(self):
  self.assertTrue(any("no following" in x for x in audit("#EXTM3U\n#EXT-X-TARGETDURATION:4\n#EXTINF:5,")["issues"]))
 def test_target(self):
  self.assertTrue(any("exceeds target" in x for x in audit("#EXTM3U\n#EXT-X-TARGETDURATION:4\n#EXTINF:5.2,\na.ts")["issues"]))
