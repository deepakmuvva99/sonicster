# Sonicster Edge Gateway - Docker Containerization

This project containerizes the Sonicster edge processing system for industrial sensor data analysis using Docker.

## Prerequisites

- Docker and Docker Compose installed
- Azure IoT Hub device connection string

## Setup

1. **Configure Azure IoT Hub Connection:**
   - Edit the `.env` file and replace the placeholder with your actual Azure IoT Hub device connection string
   - You can get this from Azure Portal → IoT Hub → Devices → Your Device → Primary Connection String

2. **Build and Run Multiple Sensors:**
   ```bash
   # Build the Docker image
   docker-compose build

   # Run all sensors (4 instances)
   docker-compose up -d

   # View logs from all sensors
   docker-compose logs -f

   # Stop all sensors
   docker-compose down
   ```

3. **Run Individual Sensors:**
   ```bash
   # Run only sensor-01
   docker-compose up -d sensor-01

   # Run specific sensors
   docker-compose up -d sensor-01 sensor-03
   ```

## Configuration

Each sensor can be configured via environment variables:

- `MACHINE_ID`: Unique identifier for the machine/sensor (e.g., IND_FAN_01)
- `SENSOR_CONDITION`: The condition to simulate (fan_off, fan_on, paper_intercepted, solid_object_intercepted)
- `AZURE_IOTHUB_DEVICE_CONNECTION_STRING`: Azure IoT Hub connection string

## Sensor Conditions

- **fan_off**: Machine is turned off
- **fan_on**: Normal operation
- **paper_intercepted**: Paper object detected (medium severity)
- **solid_object_intercepted**: Solid object detected (high severity)

## Data Storage

- Offline telemetry data is stored in the `./data` directory on the host machine
- Each container writes to its own data file based on the MACHINE_ID

## Monitoring

```bash
# View logs from all running containers
docker-compose logs -f

# View logs from specific sensor
docker-compose logs -f sensor-01

# Check container status
docker-compose ps
```

## Scaling

To add more sensors, simply add new services to the `docker-compose.yml` file following the existing pattern:

```yaml
sensor-05:
  extends:
    service: sensor-base
  container_name: sonicster-sensor-05
  environment:
    - MACHINE_ID=IND_FAN_05
    - SENSOR_CONDITION=fan_on
```

## Troubleshooting

- Ensure your Azure IoT Hub connection string is correct
- Check that the `./data` directory exists and is writable
- Verify Docker and Docker Compose are properly installed
- Use `docker-compose logs` to debug any issues