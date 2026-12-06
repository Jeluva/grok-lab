import unittest
from grok_lab.engine import Grok, GrokError


class T(unittest.TestCase):
    def test_combined(self):
        line = '1.2.3.4 - - [06/Dec/2026:10:00:01 +0000] "GET /a?x=1 HTTP/1.1" 404 - "-" "ua"'
        r = Grok("%{COMBINEDAPACHELOG}").match(line)
        self.assertEqual(r["status"], 404)
        self.assertEqual(r["client"], "1.2.3.4")
        self.assertIsNone(r["bytes"])

    def test_no_match(self):
        self.assertIsNone(Grok("%{INT:n:int}").match("abc"))

    def test_custom_and_unknown(self):
        self.assertEqual(Grok("%{ID:id}", {"ID": r"X\d+"}).match("X12"), {"id": "X12"})
        with self.assertRaises(GrokError):
            Grok("%{NOPE:a}")


if __name__ == "__main__":
    unittest.main()
