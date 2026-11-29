import random
import os
from dateutil.relativedelta import relativedelta
from faker import Faker
fake = Faker()

script_dir = os.path.dirname(__file__)
season_insert = os.path.join(script_dir, "season_insert.txt")
seasons = []

for i in range(30):
    numSeasons = random.randint(1,4)
    for j in range(numSeasons):
        season = {
                "SEASON_ID": i + (0.1 * (j + 1)) + 1,
                "MEDIA_ID": random.randint(65, 99),
                "SEASON_TITLE": random.randint(0, 49),
                "EPISODES": []
            }

        for k in range(random.randint(5,12)):
            episode = {
                "SEASON_ID": season["SEASON_ID"],
                "EPISODE_NUMBER": k + 1,
                "EPISODE_TITLE": f"{fake.word(part_of_speech="adjective")} {fake.word(part_of_speech="noun")}",
                "EPISODE_SUMMARY": fake.sentence()
            }
            season["EPISODES"].append(episode)

        seasons.append(season)


with open(season_insert, "w") as seas:
    for season in seasons:
        seas.write("INSERT INTO SEASON (SEASON_ID, MEDIA_ID, SEASON_TITLE)\n")
        seas.write(f"   VALUES ('{season["SEASON_ID"]}', '{season["MEDIA_ID"]}', '{season["SEASON_TITLE"]}');\n")

        for episode in season["EPISODES"]:
            seas.write("INSERT INTO EPISODE(SEASON_ID, EPISODE_NUMBER, EPISODE_TITLE, EPISODE_SUMMARY)\n")
            seas.write(f"   VALUES('{episode["SEASON_ID"]}', '{episode["EPISODE_NUMBER"]}', '{episode["EPISODE_TITLE"]}', '{episode["EPISODE_SUMMARY"]}');\n")

        seas.write("\n")