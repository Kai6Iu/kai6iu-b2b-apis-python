import unittest
from kai6iu_apis import Kai6IuClient, ENDPOINTS


class TestKai6IuClient(unittest.TestCase):
    def test_all_20_endpoints_registered(self):
        self.assertEqual(len(ENDPOINTS), 20)
        for name, host in ENDPOINTS.items():
            self.assertTrue(host.endswith(".p.rapidapi.com"), f"Bad host for {name}: {host}")

    def test_missing_key_raises_helpful_error(self):
        client = Kai6IuClient(rapidapi_key="")
        with self.assertRaises(ValueError) as ctx:
            client.sec_financials("AAPL")
        self.assertIn("kai6iu-api-directory.pages.dev", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
