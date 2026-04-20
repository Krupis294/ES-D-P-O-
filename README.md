# ES-D-P-O
**ESP32 Display – Dopravni Podnik Ostrava**

> Real-time public transport departure board on LilyGo T-Display S3 with MicroPython

---

## About

This project displays real-time public transport departures for Ostrava (DPO) on a **LilyGo T-Display S3** powered by an ESP32-S3 chip. Departure data is fetched live from the [dashboard.dpo.cz](https://dashboard.dpo.cz) API and rendered on the built-in ST7789 TFT display.

A physical button allows switching between two stop directions — **Poruba** and **Centrum**. Departures refresh automatically every minute.

---

## Hardware

### Required Components

- LilyGo T-Display S3
- USB-C cable for power and programming
- 2.4 GHz WiFi network *(ESP32 does not support 5 GHz)*

### Pinout

| Function         | Pin     | Note                    |
|------------------|---------|-------------------------|
| Direction toggle | GPIO14  | PULL_UP, active LOW     |
| Display          | ST7789  | Built-in, 170 x 320 px  |

---

## Project Files

| File          | Description                                          |
|---------------|------------------------------------------------------|
| `main.py`     | Main program – WiFi, API calls, departure display    |
| `config.py`   | WiFi credentials and LCD dimensions                  |
| `datetime.py` | Lightweight datetime implementation for MicroPython  |
| `st7789.py`   | ST7789 display driver for MicroPython                |
| `script.py`   | Helper scripts / testing utilities                   |

---

## Installation & Setup

### 1. Prepare the Device

Flash MicroPython firmware onto the LilyGo T-Display S3.  
Recommended version: **MicroPython v1.21+ for ESP32-S3**.

### 2. Configure WiFi

Create a `config.py` file:

```python
WIFI_SSID = 'your_network_name'
WIFI_PASSWORD = 'your_password'
LCD_WIDTH = 170
LCD_HEIGHT = 320
```

### 3. Upload Files

Using **Visual Studio Code with MicroPico**, upload the following files to the ESP32:

- `main.py`
- `config.py`
- `datetime.py`
- `st7789.py`

### 4. Run

After uploading, the device will automatically execute `main.py`. It connects to WiFi, synchronizes time via NTP, and starts displaying departures.

---

## Features

### Departure Display

- Fetches departures for stop `Třebovická` *(configurable in code)*
- Shows line number, departure time, and minutes until departure
- Automatic refresh every minute
- Blue color for **Poruba** direction, red for **Centrum** direction

### Direction Toggle – GPIO14

- Press the button to switch between Poruba and Centrum directions
- 300 ms debounce prevents multiple triggers
- Departures reload immediately after switching

### Time Synchronization

- NTP sync after WiFi connection
- Timezone **UTC+2** (Central European Summer Time)
- MicroPython epoch offset correction

---

## Changing the Stop

In `main.py`, edit the `groupID` parameter in the endpoint:

```python
"endpoint": f"navi/group/stoptimes?numberOfDepartures=30&groupID=Z50146&startTime={current_time}&lineID="
```

Stop codes can be found at [dashboard.dpo.cz](https://dashboard.dpo.cz).
---

## Dependencies

### MicroPython Libraries *(upload to device)*

| Library       | Source                          |
|---------------|---------------------------------|
| `st7789.py`   | Included in this repo           |
| `datetime.py` | Included in this repo (custom)  |
| `urequests`   | Built into MicroPython firmware |
| `ujson`       | Built into MicroPython firmware |
| `ntptime`     | Built into MicroPython firmware |

### MicroPython Notes

> **ujson vs json** – use `ujson` instead of `json`, the standard module is not fully supported on MicroPython.

> **Epoch offset** – MicroPython epoch starts at 1.1.2000, not 1.1.1970. Add `946684800` seconds to get correct Unix timestamps.

> **WiFi** – ESP32 supports **2.4 GHz only**.

---

## Links

- [GitHub Repository](https://github.com/Krupis294/ES-D-P-O-)
- [DPO Dashboard](https://dashboard.dpo.cz/)
- [LilyGo T-Display S3](https://github.com/Xinyuan-LilyGO/T-Display-S3)
- [MicroPython for ESP32](https://micropython.org/download/ESP32_GENERIC_S3/)
