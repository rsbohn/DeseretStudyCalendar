"""Generate 296x128 Sunday School schedule cards for Come Follow Me 2027 (New Testament)."""

from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from datetime import date

# 2027 Come Follow Me Schedule - New Testament
# Each entry: (sunday_date, scripture_ref, lesson_title)
SCHEDULE = [
    (date(2027,  1,  3), "Matthew 1; Luke 1",                                         "Be It unto Me According to Thy Word"),
    (date(2027,  1, 10), "Matthew 2; Luke 2",                                         "We Have Come to Worship Him"),
    (date(2027,  1, 17), "John 1",                                                    "We Have Found the Messiah"),
    (date(2027,  1, 24), "Matthew 3; Mark 1; Luke 3",                                 "Prepare Ye the Way of the Lord"),
    (date(2027,  1, 31), "Matthew 4; Luke 4–5",                                       "The Spirit of the Lord Is upon Me"),
    (date(2027,  2,  7), "John 2–4",                                                  "Ye Must Be Born Again"),
    (date(2027,  2, 14), "Matthew 5; Luke 6",                                         "Blessed Are Ye"),
    (date(2027,  2, 21), "Matthew 6–7",                                               "He Taught Them as One Having Authority"),
    (date(2027,  2, 28), "Matthew 8; Mark 2–4; Luke 7",                               "Thy Faith Hath Saved Thee"),
    (date(2027,  3,  7), "Matthew 9–10; Mark 5; Luke 9",                              "These Twelve Jesus Sent Forth"),
    (date(2027,  3, 14), "Matthew 11–12; Luke 11",                                    "I Will Give You Rest"),
    (date(2027,  3, 21), "Matthew 13; Luke 8; 13",                                    "What Is the Kingdom of God Like?"),
    (date(2027,  3, 28), "Easter",                                                    "O Grave, Where Is Thy Victory?"),
    (date(2027,  4,  4), "Matthew 14; Mark 6; John 5–6",                              "Be Not Afraid"),
    (date(2027,  4, 11), "Matthew 15–17; Mark 7–9",                                   "Thou Art the Christ"),
    (date(2027,  4, 18), "Matthew 18; Luke 10",                                       "What Shall I Do to Inherit Eternal Life?"),
    (date(2027,  4, 25), "John 7–10",                                                 "I Am the Good Shepherd"),
    (date(2027,  5,  2), "Luke 12–17; John 11",                                       "Rejoice with Me; for I Have Found My Sheep Which Was Lost"),
    (date(2027,  5,  9), "Matthew 19–20; Mark 10; Luke 18",                           "What Lack I Yet?"),
    (date(2027,  5, 16), "Matthew 21–23; Mark 11; Luke 19–20; John 12",               "Behold, Thy King Cometh"),
    (date(2027,  5, 23), "Joseph Smith—Matthew 1; Matthew 24–25; Mark 12–13; Luke 21", "The Son of Man Shall Come"),
    (date(2027,  5, 30), "Matthew 26; Mark 14; John 13",                              "In Remembrance"),
    (date(2027,  6,  6), "John 14–17",                                                "Continue Ye in My Love"),
    (date(2027,  6, 13), "Luke 22; John 18",                                          "Not My Will, but Thine, Be Done"),
    (date(2027,  6, 20), "Matthew 27; Mark 15; Luke 23; John 19",                     "It Is Finished"),
    (date(2027,  6, 27), "Matthew 28; Mark 16; Luke 24; John 20–21",                  "He Is Risen"),
    (date(2027,  7,  4), "Acts 1–5",                                                  "Ye Shall Be Witnesses unto Me"),
    (date(2027,  7, 11), "Acts 6–9",                                                  "What Wilt Thou Have Me to Do?"),
    (date(2027,  7, 18), "Acts 10–15",                                                "The Word of God Grew and Multiplied"),
    (date(2027,  7, 25), "Acts 16–21",                                                "The Lord Had Called Us for to Preach the Gospel"),
    (date(2027,  8,  1), "Acts 22–28",                                                "Be of Good Cheer: Thou Hast Testified of Me"),
    (date(2027,  8,  8), "Romans 1–6",                                                "The Power of God unto Salvation"),
    (date(2027,  8, 15), "Romans 7–16",                                               "Overcome Evil with Good"),
    (date(2027,  8, 22), "1 Corinthians 1–7",                                         "Be Perfectly Joined Together"),
    (date(2027,  8, 29), "1 Corinthians 8–13",                                        "Ye Are the Body of Christ"),
    (date(2027,  9,  5), "1 Corinthians 14–16",                                       "In Christ Shall All Be Made Alive"),
    (date(2027,  9, 12), "2 Corinthians 1–7",                                         "Be Ye Reconciled to God"),
    (date(2027,  9, 19), "2 Corinthians 8–13",                                        "God Loveth a Cheerful Giver"),
    (date(2027,  9, 26), "Galatians",                                                 "Walk in the Spirit"),
    (date(2027, 10,  3), "Ephesians",                                                 "Gather Together in One All Things in Christ"),
    (date(2027, 10, 10), "Philippians; Colossians",                                   "I Can Do All Things Through Christ Which Strengtheneth Me"),
    (date(2027, 10, 17), "1 and 2 Thessalonians",                                     "Perfect That Which Is Lacking in Your Faith"),
    (date(2027, 10, 24), "1 and 2 Timothy; Titus; Philemon",                          "Be Thou an Example of the Believers"),
    (date(2027, 10, 31), "Hebrews 1–6",                                               "Come Boldly unto the Throne of Grace"),
    (date(2027, 11,  7), "Hebrews 7–13",                                              "An High Priest of Good Things to Come"),
    (date(2027, 11, 14), "James",                                                     "Be Ye Doers of the Word, and Not Hearers Only"),
    (date(2027, 11, 21), "1 and 2 Peter",                                             "Rejoice with Joy Unspeakable and Full of Glory"),
    (date(2027, 11, 28), "1–3 John; Jude",                                            "God Is Love"),
    (date(2027, 12,  5), "Revelation 1–5",                                            "Glory, and Power, Be unto the Lamb for Ever"),
    (date(2027, 12, 12), "Revelation 6–14",                                           "They Overcame by the Blood of the Lamb"),
    (date(2027, 12, 19), "Revelation 15–22",                                          "He That Overcometh Shall Inherit All Things"),
    (date(2027, 12, 26), "Christmas",                                                 "Good Tidings of Great Joy"),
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
