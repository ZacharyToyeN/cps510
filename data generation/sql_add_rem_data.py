import random
import os
from dateutil.relativedelta import relativedelta
from faker import Faker
fake = Faker()

script_dir = os.path.dirname(__file__)
add_insert = os.path.join(script_dir, "add_rem_insert.txt")
adds = []
for i in range(100):
    add = {
        "ACTION_ID": i + 1,
        "ACCOUNT_ID": random.randint(0, 4),
        "MEDIA_ID": i,
        "ACTION": random.choice(["ADD", "REMOVE"]),
        "ACTION_DATE": fake.date_between(start_date='-30y', end_date="today")
    }

    adds.append(add)

with open(add_insert, "w") as addrem:
    for add in adds:
        addrem.write(f"INSERT INTO ADD_REMOVE (ACTION_ID, ACCOUNT_ID, MEDIA_ID, ACTION, ACTION_DATE) VALUES ({add["ACTION_ID"]}, {add["ACCOUNT_ID"]}, {add["MEDIA_ID"]}, '{add["ACTION"]}', DATE '{add["ACTION_DATE"]}');\n")

        # WHERE EXISTS CASCADE CONSTRAINTS