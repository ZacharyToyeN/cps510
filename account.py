import tkinter as tk
from tkinter import font
from PIL import ImageTk
import oracledb
import home


def drawAccount2(window:tk.Tk, cursor: oracledb.Cursor):
    
    home.drawMenu(window, cursor)
    canvas = tk.Canvas(window, width=1140, height=720, bg="blue", highlightbackground="blue")
    # topBar.grid(row=0, column=1, sticky='n')
    canvas.pack(fill="x", side="left", anchor="nw", expand=True,padx=0)

    accountText = tk.Label(canvas, text="USERNAME", height=2, font=headerFont, justify="left", anchor="w")
    accountText.grid(row=0,column=0, ipadx=20,ipady=10)
    # accountText.pack(side="left", anchor="nw", expand=True, fill="x")

    signOutB = tk.Button(canvas, text="Sign Out", font=buttonFont, padx=15, pady=5, width=10,height=5)
    signOutB.grid(row=0, column=1, ipadx=20,ipady=10)

    # accInf = tk.Canvas(window, width=1140, height=680)

    fNameB = tk.Button()

def drawAccount(window:tk.Tk, cursor: oracledb.Cursor):
    
    home.drawMenu(window)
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

    accountGet = f'''SELECT a.first_name, a.last_name, a.username, a.password_hash, aa.payment_method 
    FROM ACCOUNT a 
    JOIN ADULT_ACCOUNT aa ON a.ACCOUNT_ID = aa.ACCOUNT_ID
    WHERE a.ACCOUNT_ID = 12'''

    cursor.execute(accountGet)

    accountInfo = cursor.fetchone()
    print(accountInfo)


    accountText = tk.Label(frame, text="        USERNAME", width=76, height=2, font=headerFont, justify="center", anchor="w", bg="black", fg="white", highlightbackground="black")
    accountText.grid(row=0, column=0, columnspan=2, ipadx=10, ipady=10)

    signOutB = tk.Button(frame, text="Sign Out", width=30, height=2, font=buttonFont, highlightbackground="black")
    signOutB.grid(row=0, column=2)

    fName = tk.Label(frame, text="First Name:", width=30, height=2, font=buttonFont)
    fName.grid(row=1, column=0)
    fNvalue = tk.Label(frame, text=accountInfo[0], width=30, height=2, font=buttonFont)
    fNvalue.grid(row=1, column=1)
    fNedit = tk.Button(frame, text="edit", width=30, height=2, font=buttonFont)
    fNedit.grid(row=1,column=2)

    lName = tk.Label(frame, text="last Name:", width=30, height=2, font=buttonFont)
    lName.grid(row=2, column=0)
    lNvalue = tk.Label(frame, text=accountInfo[1], width=30, height=2, font=buttonFont)
    lNvalue.grid(row=2, column=1)
    lNedit = tk.Button(frame, text="edit", width=30, height=2, font=buttonFont)
    lNedit.grid(row=2,column=2)

    username = tk.Label(frame, text="username:", width=30, height=2, font=buttonFont)
    username.grid(row=3, column=0)
    usernameVal = tk.Label(frame, text=accountInfo[2], width=30, height=2, font=buttonFont)
    usernameVal.grid(row=3, column=1)
    usernameEdit = tk.Button(frame, text="edit", width=30, height=2, font=buttonFont)
    usernameEdit.grid(row=3,column=2)

    password = tk.Label(frame, text="password:", width=30, height=2, font=buttonFont)
    password.grid(row=4, column=0)
    passwordVal = tk.Label(frame, text=accountInfo[3], width=30, height=2, font=buttonFont)
    passwordVal.grid(row=4, column=1)
    passwordEdit = tk.Button(frame, text="edit", width=30, height=2, font=buttonFont)
    passwordEdit.grid(row=4,column=2)

    payMeth = tk.Label(frame, text="payMeth:", width=30, height=2, font=buttonFont)
    payMeth.grid(row=5, column=0)
    payMethVal = tk.Label(frame, text=accountInfo[4], width=30, height=2, font=buttonFont)
    payMethVal.grid(row=5, column=1)
    payMethEdit = tk.Button(frame, text="edit", width=30, height=2, font=buttonFont)
    payMethEdit.grid(row=5,column=2)

    childrenLabel = tk.Label(frame, text="CHILDREN", width=76, height=2, font=buttonFont, justify="center", anchor="w")
    childrenLabel.grid(row=6,column=1, columnspan=2)

    childrenGet =  f'''SELECT a.username 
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
        child1Edit = tk.Button(frame, text="edit", width=30, height=2, font=buttonFont)
        child1Edit.grid(row=rowNum,column=2)
    

    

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

drawAccount(window, cursor)

window.mainloop()

