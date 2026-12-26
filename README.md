<div align="center">

# Multi-Room Temperature and Humidity Monitoring

### ESP32-S3 sensor nodes with a touch display, MQTT telemetry and one-click OTA updates

**Phan Van Hoang Anh**<br><sub>Engineering internship, Milwaukee Vietnam · Test Lab · 2024</sub>

<p>
<img src="https://img.shields.io/badge/ESP32-S3%20T--HMI-E7352C?style=flat-square&logo=espressif&logoColor=white" alt="ESP32: S3 T-HMI">
<img src="https://img.shields.io/badge/PlatformIO-Arduino-F5822A?style=flat-square&logo=platformio&logoColor=white" alt="PlatformIO: Arduino">
<img src="https://img.shields.io/badge/MQTT-telemetry-660066?style=flat-square&logo=mqtt&logoColor=white" alt="MQTT: telemetry">
<img src="https://img.shields.io/badge/PostgreSQL-storage-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL: storage">
</p>

</div>

---

<p align="center"><img src="assets/sensor_nodes.jpg" width="56%" alt="Two sensor nodes showing live temperature and humidity"></p>

## TL;DR

Every room gets a small display node that measures, filters, shows and publishes its climate. The system was deployed in **more than 20 rooms**, and all nodes can be updated remotely in a single step.

## System overview

```mermaid
flowchart LR
  subgraph Node["Room node · ESP32-S3 T-HMI"]
    S[I2C sensor] --> C[Calibration]
    C --> K[Kalman filter]
    K --> A[50-sample average]
    A --> D[TFT display]
    SD[(SD card settings)]
  end
  A -- "MQTT / JSON" --> B[Broker]
  B --> DB[(PostgreSQL)]
  U[Firmware server] -- "OTA" --> Node
```

## Features

- **Stable readings.** Per-device linear calibration, a scalar Kalman filter, then a 50-sample moving average.
- **Remote updates.** Each node checks for new firmware at boot and every 5 minutes.
- **Self-recovery.** A 20-second watchdog restarts a node that hangs while reconnecting.
- **Field configuration.** Settings are read from an SD card, with an AES-128 helper for stored credentials.
- **Comfort index.** One 0–100 value shows how far a room is from the middle of its allowed range.

| Task | Period |
|---|---|
| Display refresh | 2 s |
| MQTT publish | 15 s |
| Firmware check | 5 min |

## Quick start

```bash
git clone https://github.com/hoanganhidi0822/Milwaukee-IoT-based-Temperature-and-Humidity-project.git
cd Milwaukee-IoT-based-Temperature-and-Humidity-project/Project1
export APP_ENC_KEY="..." APP_API_KEY="..."
pio run -e release -t upload
pio device monitor
```

Hardware: LilyGO T-HMI (ESP32-S3) and an SHT3x-class I²C sensor on SDA 16 and SCL 15, address `0x44`. Wi-Fi and MQTT settings come from the SD card. The scripts in `Server/` read the database password from `DB_PASS`.

## Payload

```json
{
  "sensor_id": "A1B2C3D4E5F6",
  "displayName": "Room 01",
  "temperature": 24.8,
  "humidity": 55.2,
  "normalized": 12.5
}
```

<sub>Illustrative values. The firmware also sends organization, department, room and line fields.</sub>

## Repository structure

| Path | Purpose |
|---|---|
| `Project1/src/main.cpp` | Main loop and filtering |
| `Project1/src/*_helper.h` | Wi-Fi, MQTT, OTA, SD card and display |
| `Project1/src/Cipher.*` | AES-128 helper |
| `Server/` | PostgreSQL connection tests |

## Security note

The AES helper uses ECB mode with a key compiled into the firmware. This hides credentials from casual inspection but does not protect against an attacker with the binary. For new designs, use ESP32 flash encryption, NVS encryption and MQTT over TLS.

---

<div align="center"><sub>Maintained by <a href="https://github.com/hoanganhidi0822">Phan Van Hoang Anh</a> · Questions and bug reports are welcome in Issues.</sub></div>
