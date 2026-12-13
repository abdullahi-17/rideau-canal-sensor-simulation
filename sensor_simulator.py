import os
import json
import time
import random
from datetime import datetime, timezone
from dotenv import load_dotenv
from azure.iot.device import IoTHubDeviceClient, Message

# Load connection strings from the .env file
load_dotenv()

# Configure the three sensor locations
sensors = [
    {
        "location": "Dows Lake",
        "connection": os.getenv("DOWS_LAKE_CONNECTION_STRING"),
        "ice": (32, 40),
        "surface": (-8, -3)
    },
    {
        "location": "Fifth Avenue",
        "connection": os.getenv("FIFTH_AVENUE_CONNECTION_STRING"),
        "ice": (25, 29),
        "surface": (-2, 0)
    },
    {
        "location": "NAC",
        "connection": os.getenv("NAC_CONNECTION_STRING"),
        "ice": (15, 24),
        "surface": (0, 3)
    }
]


# Generate random sensor readings for each location
def generate_reading(sensor):
    return {
        "location": sensor["location"],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "iceThickness": round(random.uniform(*sensor["ice"]), 2),
        "surfaceTemperature": round(random.uniform(*sensor["surface"]), 2),
        "snowAccumulation": round(random.uniform(0, 10), 2),
        "externalTemperature": round(random.uniform(-15, 3), 2)
    }


def main():
    clients = []

    try:
        # Connect each simulated device to Azure IoT Hub
        for sensor in sensors:
            if not sensor["connection"]:
                raise ValueError(
                    f"Missing connection string for {sensor['location']}"
                )

            client = IoTHubDeviceClient.create_from_connection_string(
                sensor["connection"]
            )

            client.connect()
            clients.append((sensor, client))

            print(f"Connected to {sensor['location']}")

        print("\nSensor simulation started.")
        print("Press CTRL+C to stop.\n")

        # Send sensor readings every 10 seconds
        while True:
            start = time.monotonic()

            for sensor, client in clients:
                reading = generate_reading(sensor)

                message = Message(json.dumps(reading))
                message.content_type = "application/json"
                message.content_encoding = "utf-8"

                client.send_message(message)

                print(f"Sent: {json.dumps(reading)}")

            print("-" * 60)

            elapsed = time.monotonic() - start
            time.sleep(max(0, 10 - elapsed))

    except KeyboardInterrupt:
        print("\nSimulation stopped.")

    finally:
        # Disconnect all devices when the program stops
        for sensor, client in clients:
            client.shutdown()
            print(f"Disconnected from {sensor['location']}")


if __name__ == "__main__":
    main()