import tkinter as tk
from tkinter import font
from PIL import ImageTk
import oracledb
import homePage

def drawAccount(window:tk.Tk, cursor: oracledb.Cursor, account_ID: int):
    for widget in window.winfo_children():
        widget.destroy()
    homePage.drawMenu(window, cursor)
    account = tk.Canvas(window, width=1140, height=720)
    account.pack(side="left", fill="both", anchor="w", padx=0, pady=0)

    scrollbar = tk.Scrollbar(window, orient="vertical", command=account.yview)
    scrollbar.pack(side="right", fill="y")

    account.configure(yscrollcommand=scrollbar.set)

    frame = tk.Frame(account)
    account.create_window((0, 0), window=frame, anchor="nw")

    frame.bind(
        "<Configure>",
        lambda e: account.configure(scrollregion=account.bbox("all"))
    )

    accountGet = f'''SELECT a.first_name, a.last_name, a.username, a.password_hash, a.account_type 
    FROM ACCOUNT a 
    WHERE a.ACCOUNT_ID = {account_ID}'''

    cursor.execute(accountGet)

    accountInfo = cursor.fetchone()
    print(accountInfo)
    account_type = str(accountInfo[-1])
    print(account_type)


    accountText = tk.Label(frame, text=f"Manage {accountInfo[2]}'s Account", width=76, height=2, font=headerFont, justify="center", anchor="w", bg="black", fg="white", highlightbackground="black")
    accountText.grid(row=0, column=0, columnspan=2, ipadx=10, ipady=10)

    signOutB = tk.Button(frame, text="Sign Out", width=30, height=2, font=buttonFont, highlightbackground="black")
    signOutB.grid(row=0, column=2)

    fName = tk.Label(frame, text="First Name:", width=30, height=2, font=buttonFont)
    fName.grid(row=1, column=0)
    fNvalue = tk.Label(frame, text=accountInfo[0], width=30, height=2, font=buttonFont)
    fNvalue.grid(row=1, column=1)
    # fNedit = tk.Button(frame, text="edit ✎", width=30, height=2, font=buttonFont)
    # fNedit.grid(row=1,column=2)

    lName = tk.Label(frame, text="last Name:", width=30, height=2, font=buttonFont)
    lName.grid(row=2, column=0)
    lNvalue = tk.Label(frame, text=accountInfo[1], width=30, height=2, font=buttonFont)
    lNvalue.grid(row=2, column=1)
    # lNedit = tk.Button(frame, text="edit ✎", width=30, height=2, font=buttonFont)
    # lNedit.grid(row=2,column=2)

    username = tk.Label(frame, text="username:", width=30, height=2, font=buttonFont)
    username.grid(row=3, column=0)
    usernameVal = tk.Label(frame, text=accountInfo[2], width=30, height=2, font=buttonFont)
    usernameVal.grid(row=3, column=1)
    # usernameEdit = tk.Button(frame, text="edit ✎", width=30, height=2, font=buttonFont)
    # usernameEdit.grid(row=3,column=2)

    password = tk.Label(frame, text="password:", width=30, height=2, font=buttonFont)
    password.grid(row=4, column=0)
    passwordVal = tk.Label(frame, text=accountInfo[3], width=30, height=2, font=buttonFont)
    passwordVal.grid(row=4, column=1)
    # passwordEdit = tk.Button(frame, text="edit ✎", width=30, height=2, font=buttonFont)
    # passwordEdit.grid(row=4,column=2)

    if (account_type == "ADULT"):
        # adult account
        accountGet = f'''SELECT aa.payment_method 
            FROM ADULT_ACCOUNT aa 
            JOIN ACCOUNT a ON a.ACCOUNT_ID = aa.ACCOUNT_ID
            WHERE a.ACCOUNT_ID = {account_ID}'''

        payMeth = tk.Label(frame, text="payMeth:", width=30, height=2, font=buttonFont)
        payMeth.grid(row=5, column=0)
        payMethVal = tk.Label(frame, text=accountInfo[4], width=30, height=2, font=buttonFont)
        payMethVal.grid(row=5, column=1)
        # payMethEdit = tk.Button(frame, text="edit ✎", width=30, height=2, font=buttonFont)
        # payMethEdit.grid(row=5,column=2)

        childrenLabel = tk.Label(frame, text="CHILDREN", width=76, height=2, font=buttonFont, justify="center", anchor="w")
        childrenLabel.grid(row=6,column=1, columnspan=2)

        childrenGet =  f'''SELECT a.username, a.ACCOUNT_ID 
        FROM ACCOUNT a
        JOIN MANAGES_CHILD mc ON mc.CHILD_ID = a.ACCOUNT_ID
        WHERE mc.ADULT_ID = 12'''

        cursor.execute(childrenGet)

        childrenInfo = cursor.fetchall()

        for num,child in enumerate(childrenInfo):
            rowNum = 7 + num
            child1 = tk.Label(frame, text=f"child{num + 1}:", width=30, height=2, font=buttonFont)
            child1.grid(row=rowNum, column=0)
            child1Val = tk.Label(frame, text=child[0], width=30, height=2, font=buttonFont)
            child1Val.grid(row=rowNum, column=1)
            # child1Edit = tk.Button(frame, text="edit ✎", width=30, height=2, font=buttonFont, command=lambda: drawAccount(window, cursor, childrenInfo[1]))
            # child1Edit.grid(row=rowNum,column=2)

    elif (account_type == "CHILD"):
        childGet = f''' select c.max_age_rating, c.watch_time_limit, c.spending_limit
        from child_account c
        where c.account_id = {account_ID}'''

        cursor.execute(childGet)
        childInfo = cursor.fetchone()

        maxAgeRate = tk.Label(frame, text="Max Age Rating:", width=30, height=2, font=buttonFont)
        maxAgeRate.grid(row=5, column=0)
        maxAgeRatevalue = tk.Label(frame, text=childInfo[0], width=30, height=2, font=buttonFont)
        maxAgeRatevalue.grid(row=5, column=1)
        # maxAgeRateedit = tk.Button(frame, text="edit ✎", width=30, height=2, font=buttonFont)
        # maxAgeRateedit.grid(row=5,column=2)
    
        watchTimeLimit = tk.Label(frame, text="Watch Time Limit:", width=30, height=2, font=buttonFont)
        watchTimeLimit.grid(row=3, column=0)
        watchTimeLimitVal = tk.Label(frame, text=childInfo[1], width=30, height=2, font=buttonFont)
        watchTimeLimitVal.grid(row=3, column=1)
        # watchTimeLimitEdit = tk.Button(frame, text="edit ✎", width=30, height=2, font=buttonFont)
        # watchTimeLimitEdit.grid(row=3,column=2)
    
        spendLim = tk.Label(frame, text="Spending Limit:", width=30, height=2, font=buttonFont)
        spendLim.grid(row=4, column=0)
        spendLimVal = tk.Label(frame, text=childInfo[2], width=30, height=2, font=buttonFont)
        spendLimVal.grid(row=4, column=1)
        # spendLimEdit = tk.Button(frame, text="edit ✎", width=30, height=2, font=buttonFont)
        # spendLimEdit.grid(row=4,column=2)

    elif (account_type == "ADMIN"):
        AdminLabel = tk.Label(frame, text="ADMIN ACTIONS", width=76, height=2, font=buttonFont, justify="center", anchor="w")
        AdminLabel.grid(row=5,column=1, columnspan=2)

        editMediaLabel = tk.Label(frame, text="Edit Media:", width=30, height=2, font=buttonFont, justify="center", anchor="w")
        editMediaLabel.grid(row=6,column=0)

        editMediaEdit = tk.Button(frame, text="edit ✎", width=30, height=2, font=buttonFont)
        editMediaEdit.grid(row=6,column=1)


try:
    # Connect to TMU Oracle Database
    connection = oracledb.connect(
        user="username",
        password="password",
        dsn="orsrv1.cs.torontomu.ca:1521/orcldb"
    )
    print("Successfully connected to Oracle Database!")
except oracledb.Error as error:
    print("Oracle Database Error:", error)
    exit()

cursor = connection.cursor()

window = tk.Tk()
window.title("CPS510 Project - Movie Database")
window.geometry("1330x720")
headerFont = font.Font(family="Yu Gothic UI semibold", size=15)
buttonFont = font.Font(family="Yu Gothic UI semibold", size=15)

drawAccount(window, cursor, 12)

window.mainloop()

