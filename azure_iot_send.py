from azure.iot.device import IoTHubModuleClient, IoTHubDeviceClient, Message
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def send_to_azure(data):
    """
    Send a JSON-serializable payload to Azure IoT Hub.
    Uses IoT Edge if available, otherwise direct device connection.
    """
    try:
        # Try IoT Edge environment first
        client = IoTHubModuleClient.create_from_edge_environment()
        message = Message(json.dumps(data))
        client.send_message_to_output(message, "output1")  # Send to output1
        print("✅ Sent via IoT Edge Hub")
    except (OSError, KeyError):
        # Fall back to direct device connection
        connection_string = os.getenv("AZURE_IOTHUB_DEVICE_CONNECTION_STRING")
        if not connection_string:
            print("❌ No IoT Edge environment and no device connection string found")
            return
        client = IoTHubDeviceClient.create_from_connection_string(connection_string)
        try:
            client.connect()
            message = Message(json.dumps(data))
            client.send_message(message)
            print("✅ Sent via direct device connection")
        except Exception as e:
            print(f"❌ Failed to send: {e}")
        finally:
            client.disconnect()
    finally:
        if 'client' in locals():
            client.disconnect()
