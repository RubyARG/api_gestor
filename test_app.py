import unittest
import json
from app import app

class APITestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.device = {"name": "Switch", "ip": "10.0.0.1"}

    def test_post_device(self):
        res = self.app.post('/devices', json=self.device)
        self.assertEqual(res.status_code, 201)

    def test_get_devices(self):
        res = self.app.get('/devices')
        self.assertEqual(res.status_code, 200)
        self.assertIsInstance(res.json, list)

    def test_put_device_not_found(self):
        res = self.app.put('/devices/999', json={"ip": "8.8.8.8"})
        self.assertEqual(res.status_code, 404)

    def test_delete_device_not_found(self):
        res = self.app.delete('/devices/999')
        self.assertEqual(res.status_code, 404)

if __name__ == '__main__':
    unittest.main()
