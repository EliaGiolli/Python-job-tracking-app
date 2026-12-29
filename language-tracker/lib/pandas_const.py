import pandas as pd

seed_df = pd.DataFrame(
    {
        "id": [1,2,3,4,5,6],
        "day": "2026-12-28",
        "language": ["English","Russian","Spanish","German", "Japanese", "Chinese"],
        "speaking": [0,0,0,0,0,0],
        "listening": [20,5,0,10,0,10],
        "reading": [20,5,20,30,10,0],
        "writing": [10,0,3,0,0,5],
        "vocabulary": [10,10,0,15,10,10],
        "grammar": [0,0,0,0,0,0],
        "notes": [
            "I improved my english vocab and reading skills by using the Python and Pandas docs",
            "I wrote an essay for the level C1 and read it to improve my vocab",
            "",
            "I read the second chapter of Farm der Tiere in German and worked on my reading comprehension",
            "Short story number 4 of Japanese Short Stories by Olly Richards, reading and vocab",
            "Worked on vocab of Grace Mandarin's podcast about friendship"
        ]

    }
)