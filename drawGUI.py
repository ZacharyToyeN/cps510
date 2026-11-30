import tkinter as tk
from tkinter import font
from PIL import ImageTk
import oracledb
from datetime import datetime
from dateutil.relativedelta import relativedelta
from cred import *

class GUI:
    def __init__(self):
        self.curent_account_ID = -1

        try:
            # Connect to TMU Oracle Database
            self.connection = oracledb.connect(
                user=username,
                password=password,
                dsn="orsrv1.cs.torontomu.ca:1521/orcldb"
            )
            print("Successfully connected to Oracle Database!")
        except oracledb.Error as error:
            print("Oracle Database Error:", error)
            exit()

        self.cursor = self.connection.cursor()
        self.window = tk.Tk()

        self.tinyFont = font.Font(family="Yu Gothic UI semibold", size=9)
        self.smallFont = font.Font(family="Yu Gothic UI semibold", size=10)
        self.headerFont = font.Font(family="Yu Gothic UI semibold", size=25)
        self.subHeaderFont = font.Font(family="Yu Gothic UI semibold", size=15)
        self.buttonFont = font.Font(family="Yu Gothic UI semibold", size=15)

        self.textObj = ""

    def clearWindow(self):
        for widget in self.window.winfo_children():
                widget.destroy()


    # def drawEditBox(self, returnID) -> str:
    #     self.clearWindow()
    #     text = ""
    #     submited = False
        
    #     box = tk.Canvas(self.window, width=500, height=500, bg="grey", highlightbackground="black")
    #     box.place(relx=0.5, rely=0.5, anchor="center")

    #     value = tk.Label(box, text="VALUE: ", bg="grey")
    #     value.grid(row=0, column=0, padx=5, pady=10)
    #     valueBox = tk.Text(box)
    #     valueBox.grid(row=0, column=1, padx=5, pady=10)

    #     submit = tk.Button(box, text="Log in", command=lambda: self.textObj=valueBox.get("1.0", tk.END))
    #     submit.grid(row=1, column=0, columnspan=2, padx=10, pady=15)


    def drawMenu(self):
        headerFont = font.Font(family="Yu Gothic UI semibold", size=18)
        buttonFont2 = font.Font(family="Yu Gothic UI semibold", size=12)

        menuBox = tk.Canvas(self.window, width=140, height=720, bg="grey", highlightbackground="grey")
        menuBox.pack(side="left",fill="y", anchor="w", padx=0, pady=0)

        menuText = tk.Label(self.window, text="≡ MENU", width=9, height=1, font=headerFont, bg="grey", pady=5)
        menuText.place(x=0, y=10)
        
        mediaB = tk.Button(self.window, text="MEDIA", command=lambda: self.drawMedia('''SELECT * FROM MEDIA'''), width=12, height=2, font=buttonFont2)
        mediaB.place(x=12, y=65)
        
        libraryB = tk.Button(self.window, text="LIBRARY", command=lambda: self.drawLibrary(), width=12, height=2, font=buttonFont2)
        libraryB.place(x=12, y=145)
        
        accountB = tk.Button(self.window, text="ACCOUNT", command=lambda: self.drawAccount(), width=12, height=2, font=buttonFont2)
        accountB.place(x=12, y=225)


    def drawMedia(self, MEDIA_FILTER: str):
        self.clearWindow()
        self.drawMenu()

        mediaBox = tk.Canvas(self.window, width=1140, height=720)
        mediaBox.pack(side="left", fill="both", expand=True)

        moviePoster = ImageTk.PhotoImage(file="movie poster.png")
        tvPoster = ImageTk.PhotoImage(file="tv poster.png")

        scrollbar = tk.Scrollbar(self.window, orient="vertical", command=mediaBox.yview)
        scrollbar.pack(side="right", fill="y")

        mediaBox.configure(yscrollcommand=scrollbar.set)

        frame = tk.Frame(mediaBox)
        mediaBox.create_window((0, 0), window=frame, anchor="nw")

        frame.bind(
            "<Configure>",
            lambda e: mediaBox.configure(scrollregion=mediaBox.bbox("all"))
        )

        self.cursor.execute(MEDIA_FILTER)
        mediaList = self.cursor.fetchall()
        
        for i,media in enumerate(mediaList):
            mediaPerRow = 7
            rowNum = int(i / mediaPerRow)
            colNum = i % mediaPerRow
            
            # below would work but getting a blob into the database is really anoying and no one will notice
            # print(media)
            # posterQuery = f'''
            # SELECT md.POSTER
            # FROM HAS_METADATA hm
            # JOIN METADATA md ON md.METADATA_ID = hm.METADATA_ID
            # JOIN MEDIA m ON m.MEDIA_ID = hm.MEDIA_ID
            # WHERE M.MEDIA_ID = {int(media[0])}
            # '''
            # cursor.execute(posterQuery)
            # posterBlob = cursor.fetchone()
            # print(posterBlob)
            # posterImage = ImageTk.PhotoImage(posterBlob)

            if media[2] == "MOVIE":
                mediaBut = tk.Button(frame, image=moviePoster, command=lambda media_id = media[0]: self.drawMediaPage(media_id))
                mediaBut.image = moviePoster
            else:
                mediaBut = tk.Button(frame, image=tvPoster, command=lambda media_id = media[0]: self.drawMediaPage(media_id))
                mediaBut.image = tvPoster

            mediaBut.grid(row=rowNum, column=colNum, padx=10, pady=10)

        
    def drawLibrary(self):
        library_media_filter = f'''
    SELECT c.MEDIA_ID, a.ACCOUNT_ID, m.MEDIA_TYPE
    FROM CONTRACT c
    JOIN ACCOUNT a ON a.ACCOUNT_ID = c.ACCOUNT_ID
    JOIN MEDIA m ON m.MEDIA_ID = c.MEDIA_ID
    WHERE a.ACCOUNT_ID = {self.curent_account_ID}
    ORDER BY c.CONTRACT_DATE
    '''
        self.drawMedia(library_media_filter)


    def drawChild(self, account_id: int):
        self.curent_account_ID = account_id
        self.drawAccount()
    
    def drawAccount(self):
        self.clearWindow()
        self.drawMenu()

        print("acc_ID: ", self.curent_account_ID)

        account = tk.Canvas(self.window, width=1140, height=720)
        account.pack(side="left", fill="both", anchor="w", padx=0, pady=0)

        scrollbar = tk.Scrollbar(self.window, orient="vertical", command=account.yview)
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
        WHERE a.ACCOUNT_ID = {self.curent_account_ID}'''

        self.cursor.execute(accountGet)

        accountInfo = self.cursor.fetchone()
        # print(accountInfo)
        account_type = str(accountInfo[-1])
        # print(account_type)


        accountText = tk.Label(frame, text=f"Manage {accountInfo[2]}'s Account", width=76, height=2, font=self.subHeaderFont, justify="center", anchor="w", bg="black", fg="white", highlightbackground="black")
        accountText.grid(row=0, column=0, columnspan=2, ipadx=10, ipady=10)

        signOutB = tk.Button(frame, text="Sign Out", width=30, height=2, font=self.buttonFont, highlightbackground="black", command=lambda: self.drawLogin())
        signOutB.grid(row=0, column=2)

        fName = tk.Label(frame, text="First Name:", width=30, height=2, font=self.buttonFont)
        fName.grid(row=1, column=0)
        fNvalue = tk.Text(frame, width=30, height=2, font=self.buttonFont)
        fNvalue.insert("end", accountInfo[0])
        # fNvalue = tk.Label(frame, text=accountInfo[0], width=30, height=2, font=self.buttonFont)
        fNvalue.grid(row=1, column=1)
        fNedit = tk.Button(frame, text="edit ✎", width=30, height=2, font=self.buttonFont, command=lambda: self.editAccount(accAtribute="FIRST_NAME", accValue=f"'{fNvalue.get("1.0", tk.END).split("\n")[0]}'", accType=""))
        fNedit.grid(row=1,column=2)

        lName = tk.Label(frame, text="last Name:", width=30, height=2, font=self.buttonFont)
        lName.grid(row=2, column=0)
        lNvalue = tk.Text(frame, width=30, height=2, font=self.buttonFont)
        lNvalue.insert("end", accountInfo[1])
        # lNvalue = tk.Label(frame, text=accountInfo[1], width=30, height=2, font=self.buttonFont)
        lNvalue.grid(row=2, column=1)
        lNedit = tk.Button(frame, text="edit ✎", width=30, height=2, font=self.buttonFont, command=lambda: self.editAccount(accAtribute="LAST_NAME", accValue=f"'{lNvalue.get("1.0", tk.END).split("\n")[0]}'", accType=""))
        lNedit.grid(row=2,column=2)

        username = tk.Label(frame, text="username:", width=30, height=2, font=self.buttonFont)
        username.grid(row=3, column=0)
        usernameVal = tk.Text(frame, width=30, height=2, font=self.buttonFont)
        usernameVal.insert("end", accountInfo[2])
        # usernameVal = tk.Label(frame, text=accountInfo[2], width=30, height=2, font=self.buttonFont)
        usernameVal.grid(row=3, column=1)
        usernameEdit = tk.Button(frame, text="edit ✎", width=30, height=2, font=self.buttonFont, command=lambda: self.editAccount(accAtribute="USERNAME", accValue=f"'{usernameVal.get("1.0", tk.END).split("\n")[0]}'", accType=""))
        usernameEdit.grid(row=3,column=2)

        password = tk.Label(frame, text="password:", width=30, height=2, font=self.buttonFont)
        password.grid(row=4, column=0)
        passwordVal = tk.Text(frame, width=30, height=2, font=self.buttonFont)
        passwordVal.insert("end", accountInfo[3])
        # passwordVal = tk.Label(frame, text=accountInfo[3], width=30, height=2, font=self.buttonFont)
        passwordVal.grid(row=4, column=1)
        passwordEdit = tk.Button(frame, text="edit ✎", width=30, height=2, font=self.buttonFont, command=lambda: self.editAccount(accAtribute="PASSWORD_HASH", accValue=f"'{passwordVal.get("1.0", tk.END).split("\n")[0]}'", accType=""))
        passwordEdit.grid(row=4,column=2)

        if (account_type == "ADULT"):
            # adult account
            accountGet = f'''SELECT aa.payment_method 
                FROM ADULT_ACCOUNT aa 
                JOIN ACCOUNT a ON a.ACCOUNT_ID = aa.ACCOUNT_ID
                WHERE a.ACCOUNT_ID = {self.curent_account_ID}'''

            self.cursor.execute(accountGet)
            adultInfo = self.cursor.fetchone()

            payMeth = tk.Label(frame, text="payMeth:", width=30, height=2, font=self.buttonFont)
            payMeth.grid(row=5, column=0)
            payMethVal = tk.Text(frame, width=30, height=2, font=self.buttonFont,)
            payMethVal.insert("end", adultInfo[0])
            # payMethVal = tk.Label(frame, text=adultInfo[0], width=30, height=2, font=self.buttonFont)
            payMethVal.grid(row=5, column=1)
            payMethEdit = tk.Button(frame, text="edit ✎", width=30, height=2, font=self.buttonFont, command=lambda: self.editAccount(accAtribute="PAYMENT_METHOD", accValue=f"'{payMethVal.get("1.0", tk.END).split("\n")[0]}'", accType="ADULT_"))
            payMethEdit.grid(row=5,column=2)

            childrenLabel = tk.Label(frame, text="CHILDREN", width=76, height=2, font=self.buttonFont, justify="center", anchor="w")
            childrenLabel.grid(row=6,column=1, columnspan=2)

            childrenGet =  f'''SELECT a.username, a.ACCOUNT_ID 
            FROM ACCOUNT a
            JOIN MANAGES_CHILD mc ON mc.CHILD_ID = a.ACCOUNT_ID
            WHERE mc.ADULT_ID = {self.curent_account_ID}'''

            self.cursor.execute(childrenGet)

            childrenInfo = self.cursor.fetchall()

            for num,child in enumerate(childrenInfo):
                rowNum = 7 + num
                child1 = tk.Label(frame, text=f"child{num + 1}:", width=30, height=2, font=self.buttonFont)
                child1.grid(row=rowNum, column=0)
                child1Val = tk.Label(frame, text=child[0], width=30, height=2, font=self.buttonFont)
                child1Val.grid(row=rowNum, column=1)
                child1Edit = tk.Button(frame, text="view", width=30, height=2, font=self.buttonFont, command=lambda: self.drawChild(child[1]))
                child1Edit.grid(row=rowNum,column=2)

        elif (account_type == "CHILD"):
            childGet = f''' select c.max_age_rating, c.watch_time_limit, c.spending_limit
            from child_account c
            where c.account_id = {self.curent_account_ID}'''

            self.cursor.execute(childGet)
            childInfo = self.cursor.fetchone()

            maxAgeRate = tk.Label(frame, text="Max Age Rating:", width=30, height=2, font=self.buttonFont)
            maxAgeRate.grid(row=5, column=0)
            maxAgeRatevalue = tk.Text(frame, width=30, height=2, font=self.buttonFont)
            maxAgeRatevalue.insert("end", childInfo[0])
            # maxAgeRatevalue = tk.Label(frame, text=childInfo[0], width=30, height=2, font=self.buttonFont)
            maxAgeRatevalue.grid(row=5, column=1)
            maxAgeRateedit = tk.Button(frame, text="edit ✎", width=30, height=2, font=self.buttonFont, command=lambda: self.editAccount(accAtribute="MAX_AGE_RATING", accValue=f"'{maxAgeRatevalue.get("1.0", tk.END).split("\n")[0]}'", accType="CHILD_"))
            maxAgeRateedit.grid(row=5,column=2)
        
            watchTimeLimit = tk.Label(frame, text="Watch Time Limit:", width=30, height=2, font=self.buttonFont)
            watchTimeLimit.grid(row=3, column=0)
            watchTimeLimitVal = tk.Text(frame, width=30, height=2, font=self.buttonFont)
            watchTimeLimitVal.insert("end", childInfo[1])
            # watchTimeLimitVal = tk.Label(frame, text=childInfo[1], width=30, height=2, font=self.buttonFont)
            watchTimeLimitVal.grid(row=3, column=1)
            watchTimeLimitEdit = tk.Button(frame, text="edit ✎", width=30, height=2, font=self.buttonFont, command=lambda: self.editAccount(accAtribute="WATCH_TIME_LIMIT", accValue=f"'{watchTimeLimitVal.get("1.0", tk.END).split("\n")[0]}'", accType="CHILD_"))
            watchTimeLimitEdit.grid(row=3,column=2)
        
            spendLim = tk.Label(frame, text="Spending Limit:", width=30, height=2, font=self.buttonFont)
            spendLim.grid(row=4, column=0)
            spendLimVal = tk.Text(frame, width=30, height=2, font=self.buttonFont)
            spendLimVal.insert("end", childInfo[2])
            # spendLimVal = tk.Label(frame, text=childInfo[2], width=30, height=2, font=self.buttonFont)
            spendLimVal.grid(row=4, column=1)
            spendLimEdit = tk.Button(frame, text="edit ✎", width=30, height=2, font=self.buttonFont, command=lambda: self.editAccount(accAtribute="SPENDING_LIMIT", accValue=f"'{spendLimVal.get("1.0", tk.END).split("\n")[0]}'", accType="CHILD_"))
            spendLimEdit.grid(row=4,column=2)

        elif (account_type == "ADMIN"):
            AdminLabel = tk.Label(frame, text="ADMIN ACTIONS", width=76, height=2, font=self.buttonFont, justify="center", anchor="w")
            AdminLabel.grid(row=5,column=1, columnspan=2)

            editMediaLabel = tk.Label(frame, text="Edit Media:", width=30, height=2, font=self.buttonFont, justify="center", anchor="w")
            editMediaLabel.grid(row=6,column=0)

            editMediaEdit = tk.Button(frame, text="edit ✎", width=30, height=2, font=self.buttonFont)
            editMediaEdit.grid(row=6,column=1)


    def drawMediaPage(self, media_id: int):
        self.clearWindow()
        self.drawMenu()
        mediaPage = tk.Canvas(self.window, width=1140, height=720)
        mediaPage.pack(side="left", fill="both", anchor="w", padx=0, pady=0)

        scrollbar = tk.Scrollbar(self.window, orient="vertical", command=mediaPage.yview)
        scrollbar.pack(side="right", fill="y")

        mediaPage.configure(yscrollcommand=scrollbar.set)

        frame = tk.Frame(mediaPage)
        mediaPage.create_window((0, 0), window=frame, anchor="nw")

        frame.bind(
            "<Configure>",
            lambda e: mediaPage.configure(scrollregion=mediaPage.bbox("all"))
        )

        moviePosterBig = ImageTk.PhotoImage(file="movie poster big.png")
        tvPosterBig = ImageTk.PhotoImage(file="tv poster big.png")

        mediaQuery = f'''SELECT m.TITLE, m.RELEASE_DATE, md.AGE_RATING, md.GENRE, md.SUMMARY, md.AVERAGE_RATING, m.MEDIA_TYPE
        FROM METADATA md
        JOIN HAS_METADATA HM ON HM.METADATA_ID = md.METADATA_ID
        JOIN MEDIA m ON m.MEDIA_ID = HM.MEDIA_ID
        WHERE m.MEDIA_ID = {media_id} 
    '''
        self.cursor.execute(mediaQuery)
        mediaInfo = self.cursor.fetchone()
        # print(mediaInfo)
        # print(media_id)

        if (mediaInfo[6] == "MOVIE"):
            posterImg = tk.Button(frame, image=moviePosterBig)
            posterImg.image = moviePosterBig
        else:
            posterImg = tk.Button(frame, image=tvPosterBig)
            posterImg.image = tvPosterBig

        posterImg.grid(row=0, column=0, rowspan=10, padx=5, pady=4)

        titleLab = tk.Label(frame, text=mediaInfo[0], font=self.headerFont, width=40, height=2, anchor="w", justify="left")
        titleLab.grid(row=0, column=1, columnspan=2, padx=5, pady=4)

        mediaInfoLabel = tk.Label(frame, text=f"{mediaInfo[1]}, {mediaInfo[2]}, {mediaInfo[3]}", font=self.buttonFont, width=60, height=2, anchor="w", justify="left")
        mediaInfoLabel.grid(row=1, column=1, columnspan=2, padx=5, pady=4)

        summaryLabel = tk.Label(frame, text=mediaInfo[4], font=self.buttonFont, width=60, height=2, anchor="w", justify="left")
        summaryLabel.grid(row=2, column=1, columnspan=2, padx=5, pady=4)

        userRating = tk.Label(frame, text=f"{mediaInfo[5]}/5", font=self.smallFont, width=30, heigh=2)
        userRating.grid(row=10, column=0, padx=5, pady=4)

        buyBut = tk.Button(frame, text="BUY: $10.99", font=self.buttonFont, width=30, height=2, command=lambda: self.addToLibrary(media_id, buyCont=True))
        buyBut.grid(row=11, column=0, padx=5, pady=4)

        rentBut = tk.Button(frame, text="RENT: $5.99", font=self.buttonFont, width=30, height=2, command=lambda: self.addToLibrary(media_id, buyCont=False))
        rentBut.grid(row=12, column=0, padx=5, pady=4)

        reviewLabel = tk.Label(frame, text="Reviews", font=self.smallFont, width=30, height=2, anchor="w")
        reviewLabel.grid(row=10, column=1, padx=5, pady=4)

        reviewQuery = f'''SELECT r.REVIEW_TITLE, r.RATING, r.REVIEW_DATE, r.REVIEW_TEXT
        FROM REVIEWS r
        JOIN HAS_REVIEW HR ON HR.REVIEW_ID = R.REVIEW_ID
        JOIN MEDIA m ON m.MEDIA_ID = HR.MEDIA_ID
        WHERE m.MEDIA_ID = {media_id} 
    '''
        self.cursor.execute(reviewQuery)
        reviews = self.cursor.fetchall()

        for i,review in enumerate(reviews):
            # print(review)
            reviewPerRow = 2
            rowNum = 11 + int(i / reviewPerRow)
            colNum = 1 + (i % reviewPerRow)

            reviewCanv = tk.Canvas(frame, highlightbackground="black", width=600, height=250)
            reviewCanv.grid(row=rowNum, column=colNum,pady=5)
        
            reviewTitle = tk.Label(reviewCanv, text=review[0], font=self.tinyFont, width=12, height=2)
            reviewTitle.grid(row=0, column=0, ipadx=4, ipady=2, padx=2, pady=2)
        
            reviewRate = tk.Label(reviewCanv, text=f"{review[1]}/5", font=self.tinyFont, width=12, height=2)
            reviewRate.grid(row=1, column=0, ipadx=4, ipady=2, padx=2, pady=2)
        
            reviewDate = tk.Label(reviewCanv, text=review[2].strftime('%Y-%m-%d'), font=self.tinyFont, width=12, height=2)
            reviewDate.grid(row=2, column=0, ipadx=4, ipady=2, padx=2, pady=2)
        
            reviewText = tk.Label(reviewCanv, text=review[3], font=self.tinyFont, width=35, height=6,)
            reviewText.grid(row=0, column=1, rowspan=3, ipadx=4, ipady=3, padx=2, pady=2)


    def addToLibrary(self, media_id: int, buyCont: bool):
        contract_id_query = "SELECT COUNT(*) FROM CONTRACT"
        self.cursor.execute(contract_id_query)
        contract_id = int(self.cursor.fetchone()[0]) 
        
        if (buyCont):
            expDate = 'NULL'
            amount_paid = 10.99
        else:
            expDate = f" DATE '{(datetime.today()+ relativedelta(months=1)).strftime('%Y-%m-%d')}'"
            amount_paid = 5.99

        foo = f'''INSERT INTO CONTRACT (MEDIA_ID, ACCOUNT_ID, CONTRACT_ID, CONTRACT_DATE, EXPIRY_DATE, AMOUNT_PAID)
        VALUES ({media_id}, {self.curent_account_ID}, '{contract_id}', DATE '{datetime.today().strftime('%Y-%m-%d')}', {expDate}, {amount_paid})
        '''
        # print(foo)
        self.cursor.execute(foo)

        self.connection.commit()


    def editAccount(self, accAtribute, accValue, accType):
        editQuery = f"UPDATE {accType}ACCOUNT SET {accAtribute} = {accValue} WHERE ACCOUNT_ID = {self.curent_account_ID}"
        try:
            self.cursor.execute(editQuery)
            self.connection.commit()
            print(f"Updated {accAtribute} to {accValue}\n")
        except Exception as e:
            print(e)
            print("failed to update")


    def drawLogin(self):
        self.clearWindow()
        box = tk.Canvas(self.window, width=500, height=500, bg="grey", highlightbackground="black")
        box.place(relx=0.5, rely=0.5, anchor="center")

        username = tk.Label(box, text="USERNAME: ", bg="grey")
        username.grid(row=0, column=0, padx=5, pady=10)
        userBox = tk.Text(box, width=15, heigh=1)
        userBox.insert("end", "Tod_Wil")
        userBox.grid(row=0, column=1, padx=5, pady=10)

        password = tk.Label(box, text="PASSWORD: ", bg="grey")
        password.grid(row=1, column=0, padx=5, pady=10)
        passBox = tk.Text(box, width=15, heigh=1)
        passBox.insert("end", "YYU1UYR6CO")
        passBox.grid(row=1, column=1, padx=5, pady=10)

        submit = tk.Button(box, text="Log in", command=lambda: self.loginCheck(userBox.get("1.0", tk.END).split("\n")[0], passBox.get("1.0", tk.END).split("\n")[0]))
        submit.grid(row=2, column=0, columnspan=2, padx=10, pady=15)


    def loginCheck(self, username, password):
        check = f'''SELECT A.ACCOUNT_ID FROM ACCOUNT A WHERE A.USERNAME = '{username}' AND A.PASSWORD_HASH = '{password}' '''
        self.cursor.execute(check)
        accID = self.cursor.fetchone()
        print(accID)
        
        home_media_filter = '''SELECT * FROM MEDIA'''

        if accID == None:
            retryLab = tk.Label(self.window, text="TRY AGAIN")
            retryLab.place(relx=500, y=20)
            print("failed")

        else:
            self.curent_account_ID = accID[0]
            self.drawMedia(home_media_filter)
        

    def main(self):
        self.window.title("CPS510 Project - Movie Database")
        self.window.geometry("1330x720")

        self.drawLogin()

        self.window.mainloop()

if __name__ == "__main__":
    gui = GUI()
    gui.main()