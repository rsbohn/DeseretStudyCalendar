# Sunday School Schedule 2027

Come Follow Me 2027 (New Testament) schedule tools for the Church of Jesus Christ of Latter-day Saints.

## Tools

### CLI Viewer

Display the current week's lesson in the terminal:

```bash
uv run cli.py          # current week
uv run cli.py next     # next week
uv run cli.py 23       # specific week number
uv run cli.py all      # all 52 weeks
```

### PNG Card Generator

Generate 296×128 PNG cards for all 52 weeks:

```bash
uv run generate_cards.py
```

Cards are saved to `cards/`.

### E-Ink Display (CircuitPython)

Displays the current week's lesson on a 2.9" BW ThinkInk FeatherWing connected to an ESP32-C6 Feather. Syncs time via NTP on startup.

## Hardware

- [Adafruit ESP32-C6 Feather](https://www.adafruit.com/product/5933)
- [Adafruit 2.9" BW ThinkInk FeatherWing](https://www.adafruit.com/product/4778)
- CircuitPython 10.3

## CircuitPython Setup

Copy the contents of `circuitpy/` to your `CIRCUITPY/` drive, then add fonts and libraries:

```
CIRCUITPY/
├── code.py
├── schedule.py
├── settings.toml        ← add your WiFi credentials
├── Arial-18.pcf
├── Arial-14.pcf
├── Arial-12.pcf
└── lib/
    ├── adafruit_ssd1680.mpy
    ├── adafruit_ntp.mpy
    ├── adafruit_display_text/
    └── adafruit_bitmap_font/
```

Libraries are available in the [Adafruit CircuitPython Bundle](https://github.com/adafruit/Adafruit_CircuitPython_Bundle/releases) — use the bundle matching your CircuitPython version.

Edit `settings.toml` with your network credentials:

```toml
WIFI_SSID = "your_network_name"
WIFI_PASSWORD = "your_password"
```

## Dependencies

Python dependencies are managed with [uv](https://github.com/astral-sh/uv):

```bash
uv sync
```
