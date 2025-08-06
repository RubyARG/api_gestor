 
import unittest
import json
from app import app

class APITestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_post_device(self):
        response = self.app.post('/devices', json={
            "name": "Switch",
            "ip": "10.0.0.1"
        })
        self.assertEqual(response.status_code, 201)

    def test_get_devices(self):
        response = self.app.get('/devices')
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(response.json, list)

    def test_put_device_not_found(self):
        response = self.app.put('/devices/999', json={"ip": "8.8.8.8"})
        self.assertEqual(response.status_code, 404)

    def test_delete_device_not_found(self):
        response = self.app.delete('/devices/999')
        self.assertEqual(response.status_code, 404)

if __name__ == '__main__':
    unittest.main()
import unittest
import json
from app import app

class APITestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_post_device(self):
        response = self.app.post('/devices', json={
            "name": "Switch",
            "ip": "10.0.0.1"
        })
        self.assertEqual(response.status_code, 201)

    def test_get_devices(self):
        response = self.app.get('/devices')
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(response.json, list)

    def test_put_device_not_found(self):
        response = self.app.put('/devices/999', json={"ip": "8.8.8.8"})
        self.assertEqual(response.status_code, 404)

    def test_delete_device_not_found(self):
        response = self.app.delete('/devices/999')
        self.assertEqual(response.status_code, 404)

if __name__ == '__main__':
    unittest.main()
