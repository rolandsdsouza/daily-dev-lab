import unittest

from subnet import in_subnet


class SubnetTests(unittest.TestCase):
    def test_entire_last_octet(self):
        for last in range(256):
            with self.subTest(last=last):
                self.assertEqual(in_subnet(f"192.0.2.{last}", "192.0.2.64/26"),
                                 64 <= last <= 127)

    def test_single_address(self):
        self.assertTrue(in_subnet("192.0.2.1", "192.0.2.1/32"))
        self.assertFalse(in_subnet("192.0.2.2", "192.0.2.1/32"))

    def test_default_route(self):
        self.assertTrue(in_subnet("255.255.255.255", "0.0.0.0/0"))

    def test_invalid_inputs(self):
        for ip, network in [
            ("192.0.2.256", "192.0.2.0/24"),
            ("::1", "192.0.2.0/24"),
            ("192.0.2.1", "192.0.2.0/33"),
            ("192.0.2.1", "192.0.2.1/24"),
        ]:
            with self.subTest(ip=ip, network=network):
                with self.assertRaises(ValueError):
                    in_subnet(ip, network)
