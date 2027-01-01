import unittest
from app import app

class TestApp(unittest.TestCase):
    def test_home(self):
        res = app.test_client().get("/")
        self.assertEqual(res.status_code, 200)

if __name__ == "__main__":
    unittest.main()
