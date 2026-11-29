import random
import os
from dateutil.relativedelta import relativedelta
from faker import Faker
fake = Faker()

script_dir = os.path.dirname(__file__)
buy_insert = os.path.join(script_dir, "contract_insert.txt")
contracts = []
for i in range(100):
    contract = {
        "MEDIA_ID": random.randint(0, 99),
        "ACCOUNT_ID": random.randint(0, 49),
        "CONTRACT_ID": i,
        "CONTRACT_TYPE": "BUY",
        "CONTRACT_DATE": fake.date_between(start_date='-30y', end_date="today"),
        "EXPIRY_DATE": "NULL",
        "AMOUNT_PAID": round(random.randint(0, 20) + random.random(), 2)
    }

    if i > 74:
        contract["CONTRACT_TYPE"] = "RENT"
        contract["EXPIRY_DATE"] = contract["CONTRACT_DATE"] + relativedelta(months=1)

    contracts.append(contract)

with open(buy_insert, "w") as cont:
    for num,contract in enumerate(contracts):
        cont.write("INSERT INTO CONTRACT (MEDIA_ID, ACCOUNT_ID, CONTRACT_ID, CONTRACT_DATE, EXPIRY_DATE, AMOUNT_PAID)\n")

        if num < 75:
            cont.write(f"    VALUES ({contract["MEDIA_ID"]}, {contract["ACCOUNT_ID"]}, '{contract["CONTRACT_ID"]}', DATE '{contract["CONTRACT_DATE"]}', NULL, {contract["AMOUNT_PAID"]});\n")

        else:
            cont.write(f"    VALUES ({contract["MEDIA_ID"]}, {contract["ACCOUNT_ID"]}, '{contract["CONTRACT_ID"]}', DATE '{contract["CONTRACT_DATE"]}', DATE '{contract["EXPIRY_DATE"]}', {contract["AMOUNT_PAID"]});\n")
        # if num >= 75:
        #     cont.write("INSERT INTO CONTRACT_DATE_INFO(CONTRACT_TYPE, CONTRACT_DATE, EXPIRY_DATE)\n")
        #     cont.write(f"   VALUES('{contract["CONTRACT_TYPE"]}', DATE '{contract["CONTRACT_DATE"]}', DATE '{contract["EXPIRY_DATE"]}')''','''\n")