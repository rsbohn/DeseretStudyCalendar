"""Generate 296x128 Sunday School schedule cards for Come Follow Me 2026 (Old Testament)."""

from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from datetime import date

# 2026 Come Follow Me Schedule - Old Testament
# Each entry: (sunday_date, scripture_ref, lesson_title)
SCHEDULE = [
    (date(2026,  1,  4), "Moses 1; Abraham 3",                                          "This Is My Work and My Glory"),
    (date(2026,  1, 11), "Genesis 1–2; Moses 2–3; Abraham 4–5",                         "In the Beginning God Created the Heaven and the Earth"),
    (date(2026,  1, 18), "Genesis 3–4; Moses 4–5",                                      "The Fall of Adam and Eve"),
    (date(2026,  1, 25), "Genesis 5; Moses 6",                                           "Adam and Eve"),
    (date(2026,  2,  1), "Moses 7",                                                      "Enoch"),
    (date(2026,  2,  8), "Genesis 6–11; Moses 8",                                       "Noah Found Grace in the Eyes of the Lord"),
    (date(2026,  2, 15), "Genesis 12–17; Abraham 1–2",                                  "The Abrahamic Covenant"),
    (date(2026,  2, 22), "Genesis 18–23",                                                "Sarah and Isaac"),
    (date(2026,  3,  1), "Genesis 24–33",                                                "Jacob and Esau"),
    (date(2026,  3,  8), "Genesis 37–41",                                                "Joseph in Egypt"),
    (date(2026,  3, 15), "Genesis 42–50",                                                "Joseph Forgives His Brothers"),
    (date(2026,  3, 22), "Exodus 1–6",                                                   "Moses and the Burning Bush"),
    (date(2026,  3, 29), "Exodus 7–13",                                                  "The Plagues and Passover"),
    (date(2026,  4,  5), "Easter",                                                       "Easter Sunday"),
    (date(2026,  4, 12), "Exodus 14–18",                                                 "Crossing the Red Sea"),
    (date(2026,  4, 19), "Exodus 19–20; 24; 31–34",                                     "The Ten Commandments"),
    (date(2026,  4, 26), "Exodus 35–40; Leviticus 1; 4; 16; 19",                        "The Tabernacle and Sacrifice"),
    (date(2026,  5,  3), "Numbers 11–14; 20–24; 27",                                    "Wandering in the Wilderness"),
    (date(2026,  5, 10), "Deuteronomy 6–8; 15; 18; 29–30; 34",                          "Moses on Mount Nebo"),
    (date(2026,  5, 17), "Joshua 1–8; 23–24",                                           "Joshua Leads Israel"),
    (date(2026,  5, 24), "Judges 2–4; 6–8; 13–16",                                     "Deborah and Samson"),
    (date(2026,  5, 31), "Ruth; 1 Samuel 1–7",                                          "Ruth and Samuel"),
    (date(2026,  6,  7), "1 Samuel 8–10; 13; 15–16",                                   "Saul Becomes King"),
    (date(2026,  6, 14), "1 Samuel 17–18; 24–26; 2 Samuel 5–7",                        "David and Goliath"),
    (date(2026,  6, 21), "2 Samuel 11–12; 1 Kings 3; 6–9; 11",                         "Solomon and the Temple"),
    (date(2026,  6, 28), "1 Kings 12–13; 17–22",                                        "Elijah the Prophet"),
    (date(2026,  7,  5), "2 Kings 2–7",                                                 "Elisha the Prophet"),
    (date(2026,  7, 12), "2 Kings 16–25",                                               "The Fall of Israel and Judah"),
    (date(2026,  7, 19), "2 Chronicles 14–20; 26; 30",                                  "Faithful Kings of Judah"),
    (date(2026,  7, 26), "Ezra 1; 3–7; Nehemiah 2; 4–6; 8",                            "Rebuilding Jerusalem"),
    (date(2026,  8,  2), "Esther",                                                       "Esther Saves Her People"),
    (date(2026,  8,  9), "Job 1–3; 12–14; 19; 21–24; 38–40; 42",                       "The Book of Job"),
    (date(2026,  8, 16), "Psalms 1–2; 8; 19–33; 40; 46",                               "The Psalms, Part 1"),
    (date(2026,  8, 23), "Psalms 49–51; 61–66; 69–72; 77–78; 85–86",                   "The Psalms, Part 2"),
    (date(2026,  8, 30), "Psalms 102–103; 110; 116–119; 127–128; 135–139; 146–150",    "The Psalms, Part 3"),
    (date(2026,  9,  6), "Proverbs 1–4; 15–16; 22; 31; Ecclesiastes 1–3; 11–12",      "Proverbs and Ecclesiastes"),
    (date(2026,  9, 13), "Isaiah 1–12",                                                  "Isaiah, Part 1"),
    (date(2026,  9, 20), "Isaiah 13–14; 22; 24–30; 35",                                 "Isaiah, Part 2"),
    (date(2026,  9, 27), "Isaiah 40–49",                                                 "Isaiah, Part 3"),
    (date(2026, 10,  4), "Isaiah 50–57",                                                 "Isaiah, Part 4"),
    (date(2026, 10, 11), "Isaiah 58–66",                                                 "Isaiah, Part 5"),
    (date(2026, 10, 18), "Jeremiah 1–3; 7; 16–18; 20",                                 "Jeremiah, Part 1"),
    (date(2026, 10, 25), "Jeremiah 31–33; 36–38; Lamentations 1; 3",                   "Jeremiah, Part 2"),
    (date(2026, 11,  1), "Ezekiel 1–3; 33–34; 36–37; 47",                              "Ezekiel"),
    (date(2026, 11,  8), "Daniel 1–7",                                                  "Daniel"),
    (date(2026, 11, 15), "Hosea 1–6; 10–14; Joel",                                     "Hosea and Joel"),
    (date(2026, 11, 22), "Amos; Obadiah; Jonah",                                        "Amos, Obadiah, and Jonah"),
    (date(2026, 11, 29), "Micah; Nahum; Habakkuk; Zephaniah",                          "Micah, Nahum, Habakkuk, Zephaniah"),
    (date(2026, 12,  6), "Haggai 1–2; Zechariah 1–4; 7–14",                            "Haggai and Zechariah"),
    (date(2026, 12, 13), "Malachi",                                                      "Malachi"),
    (date(2026, 12, 20), "Christmas",                                                    "Christmas Sunday"),
    (date(2026, 12, 27), "Christmas",                                                    "Christmas Sunday"),
]

CARD_W, CARD_H = 296, 128
BG_COLOR = (255, 255, 240)        # warm white
TITLE_COLOR = (30, 60, 120)       # navy blue
DATE_COLOR = (80, 80, 80)         # dark gray
REF_COLOR = (100, 60, 0)          # brown
BORDER_COLOR = (180, 150, 80)     # gold

PADDING = 8


def fit_text(draw, text, font_path, max_width, start_size=24, min_size=8):
    """Return (font, text_possibly_wrapped) that fits within max_width."""
    for size in range(start_size, min_size - 1, -1):
        try:
            font = ImageFont.truetype(font_path, size)
        except Exception:
            font = ImageFont.load_default()
        bbox = draw.textbbox((0, 0), text, font=font)
        if (bbox[2] - bbox[0]) <= max_width:
            return font, text
    return ImageFont.load_default(), text


def wrap_text(draw, text, font, max_width):
    """Wrap text into lines that fit within max_width."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        test = (current + " " + word).strip()
        bbox = draw.textbbox((0, 0), test, font=font)
        if bbox[2] - bbox[0] <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def make_card(sunday_date, scripture, title, out_path):
    img = Image.new("RGB", (CARD_W, CARD_H), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # Border
    draw.rectangle([0, 0, CARD_W - 1, CARD_H - 1], outline=BORDER_COLOR, width=3)

    inner_w = CARD_W - 2 * PADDING

    import subprocess

    def fc_match(pattern):
        r = subprocess.run(["fc-match", "--format=%{file}", pattern], capture_output=True, text=True)
        path = r.stdout.strip()
        return path if path and Path(path).exists() else None

    bold_path = fc_match("sans-serif:bold") or fc_match("sans-serif")
    reg_path = fc_match("sans-serif")

    y = PADDING

    # Date line
    date_str = sunday_date.strftime("%B %-d, %Y")
    date_font, _ = fit_text(draw, date_str, bold_path, inner_w, start_size=18)
    draw.text((PADDING, y), date_str, font=date_font, fill=DATE_COLOR)
    bbox = draw.textbbox((PADDING, y), date_str, font=date_font)
    y = bbox[3] + 4

    # Divider
    draw.line([(PADDING, y), (CARD_W - PADDING, y)], fill=BORDER_COLOR, width=1)
    y += 5

    # Title (wrapped)
    title_font = None
    for size in range(20, 7, -1):
        try:
            f = ImageFont.truetype(bold_path, size) if bold_path else ImageFont.load_default()
        except Exception:
            f = ImageFont.load_default()
        lines = wrap_text(draw, title, f, inner_w)
        total_h = sum(draw.textbbox((0, 0), l, font=f)[3] - draw.textbbox((0, 0), l, font=f)[1] + 2 for l in lines)
        # Leave room for scripture ref below
        ref_font_size = max(8, size - 4)
        try:
            ref_f = ImageFont.truetype(reg_path, ref_font_size) if reg_path else ImageFont.load_default()
        except Exception:
            ref_f = ImageFont.load_default()
        ref_lines = wrap_text(draw, scripture, ref_f, inner_w)
        ref_h = sum(draw.textbbox((0, 0), l, font=ref_f)[3] - draw.textbbox((0, 0), l, font=ref_f)[1] + 2 for l in ref_lines)
        if y + total_h + ref_h + PADDING <= CARD_H - PADDING:
            title_font = f
            title_lines = lines
            break
    if title_font is None:
        title_font = ImageFont.load_default()
        title_lines = wrap_text(draw, title, title_font, inner_w)

    for line in title_lines:
        draw.text((PADDING, y), line, font=title_font, fill=TITLE_COLOR)
        lh = draw.textbbox((0, 0), line, font=title_font)
        y += lh[3] - lh[1] + 2

    y += 3

    # Scripture reference
    ref_size = max(8, 14)
    for size in range(14, 7, -1):
        try:
            f = ImageFont.truetype(reg_path, size) if reg_path else ImageFont.load_default()
        except Exception:
            f = ImageFont.load_default()
        ref_lines = wrap_text(draw, scripture, f, inner_w)
        total_h = sum(draw.textbbox((0, 0), l, font=f)[3] - draw.textbbox((0, 0), l, font=f)[1] + 2 for l in ref_lines)
        if y + total_h <= CARD_H - PADDING:
            ref_font = f
            break
    else:
        ref_font = ImageFont.load_default()
        ref_lines = wrap_text(draw, scripture, ref_font, inner_w)

    for line in ref_lines:
        draw.text((PADDING, y), line, font=ref_font, fill=REF_COLOR)
        lh = draw.textbbox((0, 0), line, font=ref_font)
        y += lh[3] - lh[1] + 2

    img.save(out_path)


def main():
    out_dir = Path("cards")
    out_dir.mkdir(exist_ok=True)
    for i, (sunday, scripture, title) in enumerate(SCHEDULE, 1):
        filename = out_dir / f"card_{i:02d}_{sunday.strftime('%Y-%m-%d')}.png"
        make_card(sunday, scripture, title, filename)
        print(f"  {filename.name}")
    print(f"\nGenerated {len(SCHEDULE)} cards in '{out_dir}/'")


if __name__ == "__main__":
    main()
