from cred import *
import tkinter as tk
from tkinter import font
from PIL import ImageTk
import oracledb
import home

def edit(window, cursor, v, t, column, idColumn, idValue, transform=None):
    p = tk.Toplevel(window)
    p.title("Edit " + idColumn)
    p.geometry("350x160")
    p.grab_set()

    label = tk.Label(p, text="New " + idColumn + ":", font=button_font)
    label.pack(pady=10)

    inputV = tk.Entry(p, font=button_font)
    inputV.insert(0, v.cget("text"))
    inputV.pack(padx=10, pady=5, fill="x")

    errorLabel = tk.Label(p, text="", fg="red")
    errorLabel.pack()

    def save():
        newV = inputV.get().strip()

        # dont let them save nothing
        if newV == "": errorLabel.config(text="Can't be empty")
        else:
            try: #id is unique so it should be ok
                cursor.execute(f"UPDATE {t} SET {column} = '{newV}' WHERE {idColumn} = {idValue}")
                cursor.connection.commit()
            except oracledb.Error as e:
                cursor.connection.rollback()
                errorLabel.config(text="Something went wrong, error!!!!")
                print(e)
                return

            v.config(text=newV)
            p.destroy()

    saveB = tk.Button(p, text="Save", width=10, command=save)
    saveB.pack(side="left", padx=40)
    cancelB = tk.Button(p, text="Cancel", width=10, command=p.destroy)
    cancelB.pack(side="right", padx=40)

# Jon_Cla
# CLIZ8GYRK3
def signIn(usr, psd, out):
    print("fdafa")
    try:
        cursor.execute(f"SELECT ACCOUNT_ID FROM ACCOUNT WHERE username = '{usr}' AND password_hash = '{psd}'")
        row = cursor.fetchone()
    except oracledb.Error as e:
        print(e)
        out.config(text="Invalid username or password")
        return

    if not row:
        out.config(text="Wrong username or password")
    else:
        print("got ", row[0])
        drawAccount(window, cursor, row[0])
        return row[0]
        

def drawAccount2(window:tk.Tk, cursor: oracledb.Cursor):
    for widget in window.winfo_children(): # allows the display of new entities
        widget.destroy()
    home.drawMenu(window, cursor)
    canvas = tk.Canvas(window, width=1140, height=720, bg="blue", highlightbackground="blue")
    # topBar.grid(row=0, column=1, sticky='n')
    canvas.pack(fill="x", side="left", anchor="nw", expand=True,padx=0)

    accountText = tk.Label(canvas, text="USERNAME", height=2, font=header_font, justify="left", anchor="w")
    accountText.grid(row=0,column=0, ipadx=20,ipady=10)
    userIn = tk.Entry(canvas, font=button_font)
    userIn.grid(row=0,column=1, ipadx=20,ipady=10)

    passText = tk.Label(canvas, text="PASSWORD", height=2, font=header_font, justify="left", anchor="w")
    passText.grid(row=1,column=0, ipadx=20,ipady=10)
    passIn = tk.Entry(canvas, font=button_font)
    passIn.grid(row=1,column=1, ipadx=20,ipady=10)

    er = tk.Label(canvas, text="", height=2, font=header_font, justify="left", anchor="w")
    er.grid(row=2,column=2, ipadx=20,ipady=10)
    signInB = tk.Button(canvas, text="Sign In", font=button_font, padx=15, pady=5, width=10,height=5, command= lambda: signIn(userIn.get(), passIn.get(), er))
    signInB.grid(row=2, column=0, ipadx=20,ipady=10)
    



def drawAccount(window:tk.Tk, cursor: oracledb.Cursor, account_id=12):
    for widget in window.winfo_children(): # allows the display of 
        widget.destroy()
    home.drawMenu(window, cursor)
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
    # need to edit to work for all account types.
    accountGet = f'''SELECT a.first_name, a.last_name, a.username, a.password_hash, aa.payment_method 
    FROM ACCOUNT a 
    JOIN ADULT_ACCOUNT aa ON a.ACCOUNT_ID = aa.ACCOUNT_ID
    WHERE a.ACCOUNT_ID = {account_id}'''

    cursor.execute(accountGet)

    accountInfo = cursor.fetchone()
    print("ACCOUNT INFO IS",accountInfo)


    accountText = tk.Label(frame, text="        USERNAME", width=76, height=2, font=header_font, justify="center", anchor="w", bg="black", fg="white", highlightbackground="black")
    accountText.grid(row=0, column=0, columnspan=2, ipadx=10, ipady=10)

    signOutB = tk.Button(frame, text="Sign Out", width=30, height=2, font=button_font, highlightbackground="black", command=lambda: drawAccount2(window, cursor))
    signOutB.grid(row=0, column=2)

    fName = tk.Label(frame, text="First Name:", width=30, height=2, font=button_font)
    fName.grid(row=1, column=0)
    fNvalue = tk.Label(frame, text=accountInfo[0], width=30, height=2, font=button_font)
    fNvalue.grid(row=1, column=1)
    fNedit = tk.Button(frame, text="edit", width=30, height=2, font=button_font, command=lambda: edit(window, cursor, fNvalue, "ACCOUNT", "first_name", "ACCOUNT_ID", account_id))
    fNedit.grid(row=1,column=2)

    lName = tk.Label(frame, text="last Name:", width=30, height=2, font=button_font)
    lName.grid(row=2, column=0)
    lNvalue = tk.Label(frame, text=accountInfo[1], width=30, height=2, font=button_font)
    lNvalue.grid(row=2, column=1)
    lNedit = tk.Button(frame, text="edit", width=30, height=2, font=button_font, command=lambda: edit(window, cursor, lNvalue, "ACCOUNT", "last_name", "ACCOUNT_ID", account_id))
    lNedit.grid(row=2,column=2)

    username = tk.Label(frame, text="username:", width=30, height=2, font=button_font)
    username.grid(row=3, column=0)
    usernameVal = tk.Label(frame, text=accountInfo[2], width=30, height=2, font=button_font)
    usernameVal.grid(row=3, column=1)
    usernameEdit = tk.Button(frame, text="edit", width=30, height=2, font=button_font, command=lambda: edit(window, cursor, usernameVal, "ACCOUNT", "username", "ACCOUNT_ID", account_id))
    usernameEdit.grid(row=3,column=2)

    password = tk.Label(frame, text="password:", width=30, height=2, font=button_font)
    password.grid(row=4, column=0)
    passwordVal = tk.Label(frame, text=accountInfo[3], width=30, height=2, font=button_font)
    passwordVal.grid(row=4, column=1)
    passwordEdit = tk.Button(frame, text="edit", width=30, height=2, font=button_font, command=lambda: edit(window, cursor, passwordVal, "ACCOUNT", "password_hash", "ACCOUNT_ID", account_id))
    passwordEdit.grid(row=4,column=2)

    payMeth = tk.Label(frame, text="payMeth:", width=30, height=2, font=button_font)
    payMeth.grid(row=5, column=0)
    payMethVal = tk.Label(frame, text=accountInfo[4], width=30, height=2, font=button_font)
    payMethVal.grid(row=5, column=1)
    payMethEdit = tk.Button(frame, text="edit", width=30, height=2, font=button_font, command=lambda: edit(window, cursor, payMethVal, "ADULT_ACCOUNT ", "PAYMENT_METHOD", "ACCOUNT_ID", account_id))
    payMethEdit.grid(row=5,column=2)

    childrenLabel = tk.Label(frame, text="CHILDREN", width=76, height=2, font=button_font, justify="center", anchor="w")
    childrenLabel.grid(row=6,column=1, columnspan=2)

    childrenGet =  f'''SELECT a.username 
    FROM ACCOUNT a
    JOIN MANAGES_CHILD mc ON mc.CHILD_ID = a.ACCOUNT_ID
    WHERE mc.ADULT_ID = {account_id}'''

    cursor.execute(childrenGet)

    childrenInfo = cursor.fetchall()

    for num,child in enumerate(childrenInfo):
        rowNum = 7 + num
        child1 = tk.Label(frame, text=f"child{num + 1}:", width=30, height=2, font=button_font)
        child1.grid(row=rowNum, column=0)
        child1Val = tk.Label(frame, text=child[0], width=30, height=2, font=button_font)
        child1Val.grid(row=rowNum, column=1)
        child1Edit = tk.Button(frame, text="edit", width=30, height=2, font=button_font) # what am I suppose to edit here????
        child1Edit.grid(row=rowNum,column=2)

if __name__ != "__main__":
    header_font = font.Font(family="Yu Gothic UI semibold", size=15)
    button_font = font.Font(family="Yu Gothic UI semibold", size=15)
    
if __name__ == "__main__":
    try:
        # Connect to TMU Oracle Database
        connection = oracledb.connect(
            user=USERNAME,
            password=PASSWORD,
            dsn="orsrv1.cs.torontomu.ca:1521/orcldb"
        )
        print("Successfully connected to Oracle Database!")
    except oracledb.Error as error:
        print("Oracle Database Error:", error)
        exit()

    cursor = connection.cursor()

    window = tk.Tk()
    header_font = font.Font(family="Yu Gothic UI semibold", size=15)
    button_font = font.Font(family="Yu Gothic UI semibold", size=15)
    window.title("CPS510 Project - Movie Database")
    window.geometry("1330x720")
    

    drawAccount(window, cursor)

    window.mainloop()

