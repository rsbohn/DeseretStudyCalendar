# Come Follow Me 2027 - New Testament
# Each entry: (month, day, scripture_ref, lesson_title)
LESSONS = [
    ( 1,  3, "Matthew 1; Luke 1",                                         "Be It unto Me According to Thy Word"),
    ( 1, 10, "Matthew 2; Luke 2",                                         "We Have Come to Worship Him"),
    ( 1, 17, "John 1",                                                    "We Have Found the Messiah"),
    ( 1, 24, "Matthew 3; Mark 1; Luke 3",                                 "Prepare Ye the Way of the Lord"),
    ( 1, 31, "Matthew 4; Luke 4-5",                                       "The Spirit of the Lord Is upon Me"),
    ( 2,  7, "John 2-4",                                                  "Ye Must Be Born Again"),
    ( 2, 14, "Matthew 5; Luke 6",                                         "Blessed Are Ye"),
    ( 2, 21, "Matthew 6-7",                                               "He Taught Them as One Having Authority"),
    ( 2, 28, "Matthew 8; Mark 2-4; Luke 7",                               "Thy Faith Hath Saved Thee"),
    ( 3,  7, "Matthew 9-10; Mark 5; Luke 9",                              "These Twelve Jesus Sent Forth"),
    ( 3, 14, "Matthew 11-12; Luke 11",                                    "I Will Give You Rest"),
    ( 3, 21, "Matthew 13; Luke 8; 13",                                    "What Is the Kingdom of God Like?"),
    ( 3, 28, "Easter",                                                    "O Grave, Where Is Thy Victory?"),
    ( 4,  4, "Matthew 14; Mark 6; John 5-6",                              "Be Not Afraid"),
    ( 4, 11, "Matthew 15-17; Mark 7-9",                                   "Thou Art the Christ"),
    ( 4, 18, "Matthew 18; Luke 10",                                       "What Shall I Do to Inherit Eternal Life?"),
    ( 4, 25, "John 7-10",                                                 "I Am the Good Shepherd"),
    ( 5,  2, "Luke 12-17; John 11",                                       "Rejoice with Me; for I Have Found My Sheep Which Was Lost"),
    ( 5,  9, "Matthew 19-20; Mark 10; Luke 18",                           "What Lack I Yet?"),
    ( 5, 16, "Matthew 21-23; Mark 11; Luke 19-20; John 12",               "Behold, Thy King Cometh"),
    ( 5, 23, "Joseph Smith-Matthew 1; Matthew 24-25; Mark 12-13; Luke 21", "The Son of Man Shall Come"),
    ( 5, 30, "Matthew 26; Mark 14; John 13",                              "In Remembrance"),
    ( 6,  6, "John 14-17",                                                "Continue Ye in My Love"),
    ( 6, 13, "Luke 22; John 18",                                          "Not My Will, but Thine, Be Done"),
    ( 6, 20, "Matthew 27; Mark 15; Luke 23; John 19",                     "It Is Finished"),
    ( 6, 27, "Matthew 28; Mark 16; Luke 24; John 20-21",                  "He Is Risen"),
    ( 7,  4, "Acts 1-5",                                                  "Ye Shall Be Witnesses unto Me"),
    ( 7, 11, "Acts 6-9",                                                  "What Wilt Thou Have Me to Do?"),
    ( 7, 18, "Acts 10-15",                                                "The Word of God Grew and Multiplied"),
    ( 7, 25, "Acts 16-21",                                                "The Lord Had Called Us for to Preach the Gospel"),
    ( 8,  1, "Acts 22-28",                                                "Be of Good Cheer: Thou Hast Testified of Me"),
    ( 8,  8, "Romans 1-6",                                                "The Power of God unto Salvation"),
    ( 8, 15, "Romans 7-16",                                               "Overcome Evil with Good"),
    ( 8, 22, "1 Corinthians 1-7",                                         "Be Perfectly Joined Together"),
    ( 8, 29, "1 Corinthians 8-13",                                        "Ye Are the Body of Christ"),
    ( 9,  5, "1 Corinthians 14-16",                                       "In Christ Shall All Be Made Alive"),
    ( 9, 12, "2 Corinthians 1-7",                                         "Be Ye Reconciled to God"),
    ( 9, 19, "2 Corinthians 8-13",                                        "God Loveth a Cheerful Giver"),
    ( 9, 26, "Galatians",                                                 "Walk in the Spirit"),
    (10,  3, "Ephesians",                                                 "Gather Together in One All Things in Christ"),
    (10, 10, "Philippians; Colossians",                                   "I Can Do All Things Through Christ Which Strengtheneth Me"),
    (10, 17, "1 and 2 Thessalonians",                                     "Perfect That Which Is Lacking in Your Faith"),
    (10, 24, "1 and 2 Timothy; Titus; Philemon",                          "Be Thou an Example of the Believers"),
    (10, 31, "Hebrews 1-6",                                               "Come Boldly unto the Throne of Grace"),
    (11,  7, "Hebrews 7-13",                                              "An High Priest of Good Things to Come"),
    (11, 14, "James",                                                     "Be Ye Doers of the Word, and Not Hearers Only"),
    (11, 21, "1 and 2 Peter",                                             "Rejoice with Joy Unspeakable and Full of Glory"),
    (11, 28, "1-3 John; Jude",                                            "God Is Love"),
    (12,  5, "Revelation 1-5",                                            "Glory, and Power, Be unto the Lamb for Ever"),
    (12, 12, "Revelation 6-14",                                           "They Overcame by the Blood of the Lamb"),
    (12, 19, "Revelation 15-22",                                          "He That Overcometh Shall Inherit All Things"),
    (12, 26, "Christmas",                                                 "Good Tidings of Great Joy"),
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
    return f"{MONTHS[m]} {d}, 2027", scripture, title
