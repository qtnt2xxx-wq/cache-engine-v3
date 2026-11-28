import unittest
import time
from cache import CacheEngine

class TestCacheEngine(unittest.TestCase):
    def setUp(self):
        self.cache = CacheEngine()

    def test_set_and_get(self):
        self.cache.set("a", 100)
        self.assertEqual(self.cache.get("a"), 100)

    def test_ttl_expiration(self):
        self.cache.set("b", 200, ttl=1)
        self.assertEqual(self.cache.get("b"), 200)
        time.sleep(1.1)
        self.assertIsNone(self.cache.get("b"))

    def test_delete(self):
        self.cache.set("c", 300)
        self.cache.delete("c")
        self.assertIsNone(self.cache.get("c"))

if __name__ == "__main__":
    unittest.main()
