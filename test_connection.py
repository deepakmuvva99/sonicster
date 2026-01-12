import os
from azure.iot.device import IoTHubDeviceClient, Message
import json
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Load connection string from environment
connection_string = os.getenv("AZURE_IOTHUB_DEVICE_CONNECTION_STRING")
if not connection_string:
    print("❌ AZURE_IOTHUB_DEVICE_CONNECTION_STRING not found in environment")
    exit(1)

# Create device client
client = IoTHubDeviceClient.create_from_connection_string(connection_string)

try:
    # Connect to IoT Hub
    client.connect()
    print("✅ Connected to Azure IoT Hub")

    # Send a test message
    test_payload = {
        "message": "Test connection from device",
        "timestamp": "2026-01-08T00:00:00Z"
    }
    message = Message(json.dumps(test_payload))
    client.send_message(message)
    print("✅ Test message sent successfully")

except Exception as e:
    print(f"❌ Error: {e}")

finally:
    client.disconnect()
    print("Disconnected from IoT Hub")