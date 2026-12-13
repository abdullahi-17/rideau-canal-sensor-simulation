# Rideau Canal sensor simulation

This Python script sends simulated readings from three locations on the Rideau Canal Skateway to Azure IoT Hub. Each location has its own device identity. The simulator sends one JSON message per device every 10 seconds.

The [main project](https://github.com/abdullahi-17/cst8916-final-project) covers the rest of the monitoring system.

## Prerequisites

- Python 3 with pip and venv. The local test used Python 3.14.6.
- An Azure IoT Hub with three registered devices and a device connection string for each one.

## Installation

Run these commands in a macOS or Linux terminal.

```bash
git clone https://github.com/abdullahi-17/rideau-canal-sensor-simulation.git
cd rideau-canal-sensor-simulation
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

## Configuration

For a new installation, run `cp .env.example .env`. Open `.env` and paste each device's primary connection string after the matching equals sign. In the Azure portal, open your IoT Hub and select **Devices**, then select the device. Keep the connection strings out of Git and screenshots.

| Location | Device ID used in this project | Environment variable |
|---|---|---|
| Dow's Lake | dows-lake | DOWS_LAKE_CONNECTION_STRING |
| Fifth Avenue | fifth-avenue | FIFTH_AVENUE_CONNECTION_STRING |
| NAC | nac | NAC_CONNECTION_STRING |

## Run the simulator

```bash
python sensor_simulator.py
```

Look for three connection messages followed by a `Sent:` line for each location. Check the incoming telemetry metric in IoT Hub to confirm receipt. For the project test, start Stream Analytics first and leave the simulator running for at least 30 minutes. Press Ctrl+C to disconnect the devices.

## How the script works

In `sensor_simulator.py`, `python-dotenv` loads the connection strings. The `sensors` list sets the ice thickness and surface temperature ranges for each location. These ranges let the project demonstrate all three safety categories. Stream Analytics assigns the status after aggregation.

`generate_reading()` creates a timestamp and random measurements. In `main()`, the Azure IoT Device SDK connects each device and sends its reading. The loop subtracts the time spent sending messages from the 10-second wait. The `finally` block closes the connected clients when the script stops.

## Sensor data

Each message contains two strings and four numbers. The timestamp uses UTC in ISO 8601 format. Ice thickness and snow accumulation use centimetres. Both temperatures use degrees Celsius.

Example message with simulated values

```json
{
  "location": "Dows Lake",
  "timestamp": "2026-12-12T18:00:00+00:00",
  "iceThickness": 35.12,
  "surfaceTemperature": -5.4,
  "snowAccumulation": 2.1,
  "externalTemperature": -9.3
}
```

## Troubleshooting

- If Python reports a missing module, activate the virtual environment and repeat the pip installation command.
- If the script reports a missing connection string, check the variable name in `.env` and make sure it has a value.
- If a device cannot connect, check that it is enabled in IoT Hub and that its connection string belongs to that device.

## AI assistance

OpenAI Codex reviewed the simulator, tested its message loop with simulated clients, checked device connections, corrected the Git ignore rules and drafted this README. The simulator code was already present before this review.
