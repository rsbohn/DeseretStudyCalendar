"""
Sunday School Schedule Display
ESP32-C6 Feather + 2.9" BW ThinkInk FeatherWing

Connects to WiFi, syncs time via NTP, then shows the current week's
Come Follow Me lesson on the e-ink display. Refreshes daily.
"""

import time
import board
import busio
import displayio
import fourwire
import socketpool
import wifi
import adafruit_ntp
from adafruit_ssd1680 import SSD1680
from adafruit_display_text import label
from adafruit_bitmap_font import bitmap_font

import schedule

# ── Display pins (ThinkInk 2.9" BW FeatherWing) ──────────────────────────────
EPD_CS   = board.D9
EPD_DC   = board.D10
EPD_RST  = board.D11
EPD_BUSY = board.D12

# ── Fonts ─────────────────────────────────────────────────────────────────────
FONT_LARGE  = bitmap_font.load_font("/Arial-18.pcf")
FONT_MEDIUM = bitmap_font.load_font("/Arial-14.pcf")
FONT_SMALL  = bitmap_font.load_font("/Arial-12.pcf")

BLACK = 0x000000
WHITE = 0xFFFFFF


def get_ntp_time():
    pool = socketpool.SocketPool(wifi.radio)
    ntp = adafruit_ntp.NTP(pool, tz_offset=0)  # UTC; adjust tz_offset for local time
    return ntp.datetime  # struct_time


def wrap(text, font, max_px):
    """Split text into lines that fit within max_px wide."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        test = (current + " " + word).strip()
        bx, _, bw, _ = font.get_bounding_box()
        # Estimate width: average char width * len (bitmap_font doesn't have textbbox)
        # Use glyph-by-glyph measurement
        w = sum((font.get_glyph(ord(c)) or font.get_glyph(ord('?'))).shift_x
                for c in test if font.get_glyph(ord(c)))
        if w <= max_px:
            current = test
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def render(date_str, scripture, title):
    displayio.release_displays()

    spi = busio.SPI(board.SCK, board.MOSI, board.MISO)
    bus = fourwire.FourWire(
        spi, command=EPD_DC, chip_select=EPD_CS,
        reset=EPD_RST, baudrate=1_000_000
    )
    display = SSD1680(
        bus, width=296, height=128, rotation=90,
        busy_pin=EPD_BUSY,
        black_bits_inverted=False,
        color_bits_inverted=False,
    )

    group = displayio.Group()

    # White background
    bg_bitmap = displayio.Bitmap(296, 128, 1)
    bg_palette = displayio.Palette(1)
    bg_palette[0] = WHITE
    group.append(displayio.TileGrid(bg_bitmap, pixel_shader=bg_palette, x=0, y=0))

    PAD = 5
    y = PAD

    # Date
    date_label = label.Label(FONT_MEDIUM, text=date_str, color=BLACK, x=PAD, y=y + 8)
    group.append(date_label)
    y += 20

    # Divider line
    div = displayio.Bitmap(286, 1, 1)
    div_pal = displayio.Palette(1)
    div_pal[0] = BLACK
    group.append(displayio.TileGrid(div, pixel_shader=div_pal, x=PAD, y=y))
    y += 5

    # Title (try large font, fall back to medium if it won't fit)
    title_lines = wrap(title, FONT_LARGE, 286)
    if len(title_lines) > 2:
        title_lines = wrap(title, FONT_MEDIUM, 286)
        title_font = FONT_MEDIUM
        line_h = 18
    else:
        title_font = FONT_LARGE
        line_h = 22

    for line in title_lines:
        lbl = label.Label(title_font, text=line, color=BLACK, x=PAD, y=y + line_h // 2)
        group.append(lbl)
        y += line_h

    y += 3

    # Scripture reference (small font, may wrap)
    ref_lines = wrap(scripture, FONT_SMALL, 286)
    for line in ref_lines:
        lbl = label.Label(FONT_SMALL, text=line, color=BLACK, x=PAD, y=y + 6)
        group.append(lbl)
        y += 13

    display.root_group = group
    display.refresh()
    print("Display refreshed.")

    # Wait for e-ink to finish, then hold
    time.sleep(display.time_to_refresh + 1)


# ── Main ──────────────────────────────────────────────────────────────────────
t = get_ntp_time()

month, day = t.tm_mon, t.tm_mday
date_str, scripture, title = schedule.get_lesson(month, day)

print(f"Date: {date_str}")
print(f"Lesson: {title}")
print(f"Scripture: {scripture}")

render(date_str, scripture, title)

# Deep sleep until tomorrow (saves power on battery)
# Uncomment if running on battery:
# import alarm
# time_alarm = alarm.time.TimeAlarm(monotonic_time=time.monotonic() + 86400)
# alarm.exit_and_deep_sleep_until_alarms(time_alarm)

# Otherwise just loop and refresh daily
while True:
    time.sleep(86400)
    t = get_ntp_time()
    date_str, scripture, title = schedule.get_lesson(t.tm_mon, t.tm_mday)
    render(date_str, scripture, title)
