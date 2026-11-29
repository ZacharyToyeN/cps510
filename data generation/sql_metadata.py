import random
import string

from faker import Faker
import os
script_dir = os.path.dirname(__file__)
meta_insert = os.path.join(script_dir, "meta_insert.txt")

with open("movie poster.png", "rb") as file:
    movie_blob = file.read(65535)

with open("tv poster.png", "rb") as file:
    tv_blob = file.read(65535)

fake = Faker()
age_ratings = ["G", "PG", "14A", "18A", "R"]
genres = ["Action", "Adventure", "Comedy", "Crime", "Drama", "Horror", "Mystery"]
meta_dat_list = []
for i in range(100):
    meta_dat = {
        "METADATA_ID": i,
        "POSTER": movie_blob,
        "SUMMARY": fake.sentence(),
        "AGE_RATING": random.choice(age_ratings),
        "GENRE": random.choice(genres),
        "AVERAGE_RATING": round(random.random() + random.randint(0, 4), 1),
        "CREDITS": f"Dir. {fake.name()}"
    }

    if i > 64: 
        meta_dat["POSTER"] = tv_blob

    meta_dat_list.append(meta_dat)

with open(meta_insert, "w") as met:
    for meta in meta_dat_list:
        met.write("INSERT INTO METADATA (METADATA_ID, POSTER, SUMMARY, AGE_RATING, GENRE, AVERAGE_RATING, CREDITS)\n")
        met.write(f"VALUES ({meta["METADATA_ID"]}, utl_raw.cast_to_raw('{meta["POSTER"]}'), '{meta["SUMMARY"]}', '{meta["AGE_RATING"]}', '{meta["GENRE"]}', {meta["AVERAGE_RATING"]}, '{meta["CREDITS"]}')''','''\n")

    met.write("\n")

    for i in range(100):
        met.write(f"INSERT INTO HAS_METADATA (MEDIA_ID, METADATA_ID) VALUES ({i}, {i})''','''\n")