import random
import string

from faker import Faker
import os
script_dir = os.path.dirname(__file__)
media_insert = os.path.join(script_dir, "media_insert.txt")
'''
media
    -     media_id: number
    -        title: string
    -   media type: string (MOVE | TV_SHOW)
    - release date: string

movie
    - runtime: number (minutes)

'''
fake = Faker()

numMovies = 65
numTV = 35
mediaList = []
for i in range(numMovies + numTV):
    media_dat = {
        "MEDIA_ID": i,
        "TITLE": f"{fake.word(part_of_speech="adjective")} {fake.word(part_of_speech="noun")}",
        "MEDIA_TYPE": "MOVIE",
        "RELEASE_DATE": fake.date_between(start_date='-30y', end_date="today")
    }
    if i < numMovies:
        media_dat["RUNTIME_MINUTES"] = random.randint(30, 200)
    else:
        media_dat["MEDIA_TYPE"] = "TV_SHOW"

    mediaList.append(media_dat)

with open(media_insert, "w") as med:
    for num,media in enumerate(mediaList):
        med.write("INSERT INTO MEDIA (MEDIA_ID, TITLE, MEDIA_TYPE, RELEASE_DATE)\n")
        med.write(f"VALUES ({media["MEDIA_ID"]}, '{media["TITLE"]}', '{media["MEDIA_TYPE"]}', DATE '{media["RELEASE_DATE"]}');\n")

        if (num == numMovies - 1): med.write("\n")

    med.write("\n")

    for media in mediaList[:numMovies]:
        med.write(f"INSERT INTO MOVIE (MEDIA_ID, RUNTIME_MINUTES) VALUES ({media["MEDIA_ID"]}, {media["RUNTIME_MINUTES"]});\n")

    med.write("\n")

    for media in mediaList[numMovies:]:
        med.write(f"INSERT INTO TV_SHOW (MEDIA_ID) VALUES ({media["MEDIA_ID"]});\n")