# Come Follow Me 2026 - Old Testament
# Each entry: (month, day, scripture_ref, lesson_title)
LESSONS = [
    ( 1,  4, "Moses 1; Abraham 3",                               "This Is My Work and My Glory"),
    ( 1, 11, "Genesis 1-2; Moses 2-3; Abraham 4-5",              "In the Beginning God Created the Heaven and the Earth"),
    ( 1, 18, "Genesis 3-4; Moses 4-5",                           "The Fall of Adam and Eve"),
    ( 1, 25, "Genesis 5; Moses 6",                               "Adam and Eve"),
    ( 2,  1, "Moses 7",                                          "Enoch"),
    ( 2,  8, "Genesis 6-11; Moses 8",                            "Noah Found Grace in the Eyes of the Lord"),
    ( 2, 15, "Genesis 12-17; Abraham 1-2",                       "The Abrahamic Covenant"),
    ( 2, 22, "Genesis 18-23",                                    "Sarah and Isaac"),
    ( 3,  1, "Genesis 24-33",                                    "Jacob and Esau"),
    ( 3,  8, "Genesis 37-41",                                    "Joseph in Egypt"),
    ( 3, 15, "Genesis 42-50",                                    "Joseph Forgives His Brothers"),
    ( 3, 22, "Exodus 1-6",                                       "Moses and the Burning Bush"),
    ( 3, 29, "Exodus 7-13",                                      "The Plagues and Passover"),
    ( 4,  5, "Easter",                                           "Easter Sunday"),
    ( 4, 12, "Exodus 14-18",                                     "Crossing the Red Sea"),
    ( 4, 19, "Exodus 19-20; 24; 31-34",                          "The Ten Commandments"),
    ( 4, 26, "Exodus 35-40; Leviticus 1; 4; 16; 19",             "The Tabernacle and Sacrifice"),
    ( 5,  3, "Numbers 11-14; 20-24; 27",                         "Wandering in the Wilderness"),
    ( 5, 10, "Deuteronomy 6-8; 15; 18; 29-30; 34",               "Moses on Mount Nebo"),
    ( 5, 17, "Joshua 1-8; 23-24",                                "Joshua Leads Israel"),
    ( 5, 24, "Judges 2-4; 6-8; 13-16",                          "Deborah and Samson"),
    ( 5, 31, "Ruth; 1 Samuel 1-7",                               "Ruth and Samuel"),
    ( 6,  7, "1 Samuel 8-10; 13; 15-16",                        "Saul Becomes King"),
    ( 6, 14, "1 Samuel 17-18; 24-26; 2 Samuel 5-7",             "David and Goliath"),
    ( 6, 21, "2 Samuel 11-12; 1 Kings 3; 6-9; 11",              "Solomon and the Temple"),
    ( 6, 28, "1 Kings 12-13; 17-22",                             "Elijah the Prophet"),
    ( 7,  5, "2 Kings 2-7",                                      "Elisha the Prophet"),
    ( 7, 12, "2 Kings 16-25",                                    "The Fall of Israel and Judah"),
    ( 7, 19, "2 Chronicles 14-20; 26; 30",                       "Faithful Kings of Judah"),
    ( 7, 26, "Ezra 1; 3-7; Nehemiah 2; 4-6; 8",                 "Rebuilding Jerusalem"),
    ( 8,  2, "Esther",                                           "Esther Saves Her People"),
    ( 8,  9, "Job 1-3; 12-14; 19; 21-24; 38-40; 42",            "The Book of Job"),
    ( 8, 16, "Psalms 1-2; 8; 19-33; 40; 46",                    "The Psalms, Part 1"),
    ( 8, 23, "Psalms 49-51; 61-66; 69-72; 77-78; 85-86",        "The Psalms, Part 2"),
    ( 8, 30, "Psalms 102-103; 110; 116-119; 127-128; 135-150",  "The Psalms, Part 3"),
    ( 9,  6, "Proverbs 1-4; 15-16; 22; 31; Ecclesiastes 1-3",  "Proverbs and Ecclesiastes"),
    ( 9, 13, "Isaiah 1-12",                                      "Isaiah, Part 1"),
    ( 9, 20, "Isaiah 13-14; 22; 24-30; 35",                     "Isaiah, Part 2"),
    ( 9, 27, "Isaiah 40-49",                                     "Isaiah, Part 3"),
    (10,  4, "Isaiah 50-57",                                     "Isaiah, Part 4"),
    (10, 11, "Isaiah 58-66",                                     "Isaiah, Part 5"),
    (10, 18, "Jeremiah 1-3; 7; 16-18; 20",                      "Jeremiah, Part 1"),
    (10, 25, "Jeremiah 31-33; 36-38; Lamentations 1; 3",        "Jeremiah, Part 2"),
    (11,  1, "Ezekiel 1-3; 33-34; 36-37; 47",                   "Ezekiel"),
    (11,  8, "Daniel 1-7",                                       "Daniel"),
    (11, 15, "Hosea 1-6; 10-14; Joel",                          "Hosea and Joel"),
    (11, 22, "Amos; Obadiah; Jonah",                             "Amos, Obadiah, and Jonah"),
    (11, 29, "Micah; Nahum; Habakkuk; Zephaniah",               "Micah, Nahum, Habakkuk, Zephaniah"),
    (12,  6, "Haggai 1-2; Zechariah 1-4; 7-14",                 "Haggai and Zechariah"),
    (12, 13, "Malachi",                                          "Malachi"),
    (12, 20, "Christmas",                                        "Christmas Sunday"),
    (12, 27, "Christmas",                                        "Christmas Sunday"),
]

MONTHS = ["", "January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December"]

def get_lesson(month, day):
    """Return (date_str, scripture, title) for the Sunday on or before month/day."""
    best = None
    for m, d, scripture, title in LESSONS:
        if (m, d) <= (month, day):
            best = (m, d, scripture, title)
        else:
            break
    if best is None:
        best = LESSONS[0]
    m, d, scripture, title = best
    return f"{MONTHS[m]} {d}, 2026", scripture, title
