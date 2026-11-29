import random
import string

from faker import Faker
import os
script_dir = os.path.dirname(__file__)
accounts = os.path.join(script_dir, "accounts_data.csv")
acc_insert = os.path.join(script_dir, "acc_inset.txt")
'''
Accounts: 
    -   account_id: number
    -   First Name: string
    -    last name: string
    -     username: string
    -     password: string
    - account type: string ("ADMIN","ADULT","CHILD")
    - created Date: date
'''
'''
Adult Account:
    - payment method: "CREDIT", "PAYPAL", "DEBIT"
'''
'''
child account:
    -   max_age rating: string: 'G', 'PG', '14A', '18A', 'R'
    - watch time limit: int: >=0
    -   spending limit: int: >= 0
'''
fake = Faker()
pay_meths = ["CREDIT", "PAYPAL", "DEBIT"]
age_ratings = ["G", "PG", "14A", "18A", "R"]
a = [[]]
a.pop(0)
a2 = []
numAdmin = 5
numAdult = 30
numChild = 15
# a2.pop(0)
usernames = []
for i in range(numAdmin + numAdult + numChild):

    acc_dat = {
        "ACCOUNT_ID": i,
        "FIRST_NAME": fake.first_name(),
        "LAST_NAME": fake.last_name(),
        "USERNAME": "",
        "PASSWORD_HASH": ''.join(random.choices(string.ascii_uppercase + string.digits, k=10)),
        "ACCOUNT_TYPE": "ADMIN",
        "CREATED_DATE": fake.date_between(start_date='-30y', end_date="today"),
    }
    
    
    if i >= numAdmin and i < numAdmin + numAdult:
        acc_dat["ACCOUNT_TYPE"] = "ADULT"
        acc_dat["PAYMENT_METHOD"] = random.choice(pay_meths)

    elif i > 34:
        acc_dat["ACCOUNT_TYPE"] = "CHILD"
        parrent_num = random.randint(numAdmin, numAdmin + numAdult)

        acc_dat["LAST_NAME"] = a2[parrent_num]["LAST_NAME"]
        acc_dat["CREATED_DATE"] = a2[parrent_num]["CREATED_DATE"]

        acc_dat["MAX_AGE_RATING"] = random.choice(age_ratings)
        acc_dat["WATCH_TIME_LIMIT"] = random.randint(0, 200)
        acc_dat["SPENDING_LIMIT"] = random.randint(0, 100)
        acc_dat['parrent_num'] = parrent_num
        a2[parrent_num]['child_num'] = i

    acc_dat["USERNAME"] = acc_dat["FIRST_NAME"][:3] + "_" + acc_dat["LAST_NAME"][:3]
    
    if usernames.count(acc_dat["USERNAME"]) > 0:
        acc_dat["USERNAME"] += str(usernames.count(acc_dat["USERNAME"]))
        print(f"we got one: {acc_dat["USERNAME"]}")

    usernames.append(acc_dat["USERNAME"])

    # a.append([str(i), first, last, username, password, account_type, date])
    
    a.append(list(map(lambda x: str(x), acc_dat.values())))
    a2.append(acc_dat)
    # print(f'added new account, num accounts: {len(a)}\n')

with open(acc_insert, "w") as ins:
    for acc_dat in a2:
        ins.write("INSERT INTO ACCOUNT (ACCOUNT_ID, FIRST_NAME, LAST_NAME, USERNAME, PASSWORD_HASH, ACCOUNT_TYPE, CREATED_DATE)\n")
        ins.write(f"VALUES ({acc_dat["ACCOUNT_ID"]}, '{acc_dat["FIRST_NAME"]}', '{acc_dat["LAST_NAME"]}', '{acc_dat["USERNAME"]}', '{acc_dat["PASSWORD_HASH"]}', '{acc_dat["ACCOUNT_TYPE"]}', DATE '{acc_dat["CREATED_DATE"]}');\n")
    ins.write("\n")
    
    for num,acc_dat in enumerate(a2):
        if num < numAdmin:
            ins.write(f'INSERT INTO ADMIN_ACCOUNT (ACCOUNT_ID) VALUES ({acc_dat["ACCOUNT_ID"]});\n')
        elif num < numAdmin + numAdult:
            ins.write(f"INSERT INTO ADULT_ACCOUNT (ACCOUNT_ID, PAYMENT_METHOD) VALUES ({acc_dat["ACCOUNT_ID"]}, '{acc_dat["PAYMENT_METHOD"]}');\n")
        else:
            ins.write("INSERT INTO CHILD_ACCOUNT (ACCOUNT_ID, MAX_AGE_RATING, WATCH_TIME_LIMIT, SPENDING_LIMIT)\n")
            ins.write(f"VALUES ({acc_dat["ACCOUNT_ID"]}, '{acc_dat["MAX_AGE_RATING"]}', {acc_dat["WATCH_TIME_LIMIT"]}, {acc_dat["SPENDING_LIMIT"]});\n")

        if num == numAdmin - 1 or num == numAdmin + numAdult - 1:
            ins.write("\n")

    ins.write("\n")

    for acc_dat in a2[numAdmin + numAdult:]:
        ins.write(f"INSERT INTO MANAGES_CHILD (ADULT_ID, CHILD_ID) VALUES ({acc_dat["parrent_num"]}, {acc_dat["ACCOUNT_ID"]});\n")
        ins.write(f"INSERT INTO CREATES_CHILD (ADULT_ID, CHILD_ID) VALUES ({acc_dat["parrent_num"]}, {acc_dat["ACCOUNT_ID"]});\n")

# {acc_dat[""]}



# for b in a:
#     for e,m in enumerate(b):
#         if e < 6:
#             print(m, end=",")
#         else:
#             print(m)
    

with open(accounts, "w") as data:
    for line_num,acc_dat in enumerate(a):
        foo = ','.join(acc_dat)
        data.write(foo)
        if line_num < len(a) - 1: data.write('\n')