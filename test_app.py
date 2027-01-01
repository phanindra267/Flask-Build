import unittest
from app import app

class TestApp(unittest.TestCase):
    def test_home(self):
        self.assertEqual(app.test_client().get("/").status_code, 200)
