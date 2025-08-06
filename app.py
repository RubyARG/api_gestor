 
from flask import Flask, jsonify, request
import json, os

app = Flask(__name__)
DATA_FILE = 'devices.json'

def load_devices():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def save_devices(devices):
    with open(DATA_FILE, 'w') as f:
        json.dump(devices, f, indent=4)

@app.route('/devices', methods=['GET'])
def get_devices():
    return jsonify(load_devices()), 200

@app.route('/devices', methods=['POST'])
def add_device():
    devices = load_devices()
    new_device = request.json
    if not new_device.get("name") or not new_device.get("ip"):
        return jsonify({"error": "Datos incompletos"}), 400
    new_device["id"] = len(devices) + 1
    devices.append(new_device)
    save_devices(devices)
    return jsonify(new_device), 201

@app.route('/devices/<int:device_id>', methods=['PUT'])
def update_device(device_id):
    devices = load_devices()
    for device in devices:
        if device['id'] == device_id:
            device.update(request.json)
            save_devices(devices)
            return jsonify(device), 200
    return jsonify({"error": "Dispositivo no encontrado"}), 404

@app.route('/devices/<int:device_id>', methods=['DELETE'])
def delete_device(device_id):
    devices = load_devices()
    new_devices = [d for d in devices if d['id'] != device_id]
    if len(new_devices) == len(devices):
        return jsonify({"error": "Dispositivo no encontrado"}), 404
    save_devices(new_devices)
    return jsonify({"message": "Dispositivo eliminado"}), 200

if __name__ == '__main__':
    app.run(debug=True)
