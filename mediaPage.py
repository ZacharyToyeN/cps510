import tkinter as tk
from tkinter import font
from PIL import ImageTk
import oracledb
import homePage
from datetime import datetime
from dateutil.relativedelta import relativedelta


def drawMediaPage(window: tk.Tk, cursor: oracledb.Cursor, media_id: int):
    
    for widget in window.winfo_children():
        widget.destroy()
    
    homePage.drawMenu(window, cursor)
    mediaPage = tk.Canvas(window, width=1140, height=720)
    mediaPage.pack(side="left", fill="both", anchor="w", padx=0, pady=0)

    scrollbar = tk.Scrollbar(window, orient="vertical", command=mediaPage.yview)
    scrollbar.pack(side="right", fill="y")

    mediaPage.configure(yscrollcommand=scrollbar.set)

    frame = tk.Frame(mediaPage)
    mediaPage.create_window((0, 0), window=frame, anchor="nw")

    frame.bind(
        "<Configure>",
        lambda e: mediaPage.configure(scrollregion=mediaPage.bbox("all"))
    )

    moviePoster = ImageTk.PhotoImage(file="movie poster big.png")
    tvPoster = ImageTk.PhotoImage(file="tv poster big.png")

    mediaQuery = f'''SELECT m.TITLE, m.RELEASE_DATE, md.AGE_RATING, md.GENRE, md.SUMMARY, md.AVERAGE_RATING
    FROM METADATA md
    JOIN HAS_METADATA HM ON HM.METADATA_ID = md.METADATA_ID
    JOIN MEDIA m ON m.MEDIA_ID = HM.MEDIA_ID
    WHERE m.MEDIA_ID = {media_id} 
'''
    cursor.execute(mediaQuery)
    mediaInfo = cursor.fetchone()
    print(mediaInfo)

    posterImg = tk.Button(frame, image=moviePoster)
    posterImg.grid(row=0, column=0, rowspan=10, padx=5, pady=4)
    posterImg.image = moviePoster

    titleLab = tk.Label(frame, text=mediaInfo[0], font=headerFont, width=40, height=2, anchor="w", justify="left")
    titleLab.grid(row=0, column=1, columnspan=2, padx=5, pady=4)

    mediaInfoLabel = tk.Label(frame, text=f"{mediaInfo[1]}, {mediaInfo[2]}, {mediaInfo[3]}", font=buttonFont, width=60, height=2, anchor="w", justify="left")
    mediaInfoLabel.grid(row=1, column=1, columnspan=2, padx=5, pady=4)

    summaryLabel = tk.Label(frame, text=mediaInfo[4], font=buttonFont, width=60, height=2, anchor="w", justify="left")
    summaryLabel.grid(row=2, column=1, columnspan=2, padx=5, pady=4)

    userRating = tk.Label(frame, text=f"{mediaInfo[5]}/5", font=smallFont, width=30, heigh=2)
    userRating.grid(row=10, column=0, padx=5, pady=4)

    buyBut = tk.Button(frame, text="BUY: $10.99", font=buttonFont, width=30, height=2, command=lambda: addToLibrary(cursor, media_id, account_id=12, buyCont=True))
    buyBut.grid(row=11, column=0, padx=5, pady=4)

    rentBut = tk.Button(frame, text="RENT: $5.99", font=buttonFont, width=30, height=2, command=lambda: addToLibrary(cursor, media_id, account_id=12, buyCont=False))
    rentBut.grid(row=12, column=0, padx=5, pady=4)

    reviewLabel = tk.Label(frame, text="Reviews", font=smallFont, width=30, height=2, anchor="w")
    reviewLabel.grid(row=10, column=1, padx=5, pady=4)

    reviewQuery = f'''SELECT r.REVIEW_TITLE, r.RATING, r.REVIEW_DATE, r.REVIEW_TEXT
    FROM REVIEWS r
    JOIN HAS_REVIEW HR ON HR.REVIEW_ID = R.REVIEW_ID
    JOIN MEDIA m ON m.MEDIA_ID = HR.MEDIA_ID
    WHERE m.MEDIA_ID = {media_id} 
'''
    cursor.execute(reviewQuery)
    reviews = cursor.fetchall()

    for i,review in enumerate(reviews):
        print(review)
        reviewPerRow = 2
        rowNum = 11 + int(i / reviewPerRow)
        colNum = 1 + (i % reviewPerRow)

        reviewCanv = tk.Canvas(frame, highlightbackground="black", width=600, height=250)
        reviewCanv.grid(row=rowNum, column=colNum,pady=5)
    
        reviewTitle = tk.Label(reviewCanv, text=review[0], font=tinyFont, width=12, height=2)
        reviewTitle.grid(row=0, column=0, ipadx=4, ipady=2, padx=2, pady=2)
    
        reviewRate = tk.Label(reviewCanv, text=f"{review[1]/5}", font=tinyFont, width=12, height=2)
        reviewRate.grid(row=1, column=0, ipadx=4, ipady=2, padx=2, pady=2)
    
        reviewDate = tk.Label(reviewCanv, text=review[2].strftime('%Y-%m-%d'), font=tinyFont, width=12, height=2)
        reviewDate.grid(row=2, column=0, ipadx=4, ipady=2, padx=2, pady=2)
    
        reviewText = tk.Label(reviewCanv, text=review[3], font=tinyFont, width=35, height=6,)
        reviewText.grid(row=0, column=1, rowspan=3, ipadx=4, ipady=3, padx=2, pady=2)

def addToLibrary(cursor: oracledb.Cursor, media_id: int, account_id: int, buyCont: bool):
    contract_id_query = "SELECT COUNT(*) FROM CONTRACT"
    cursor.execute(contract_id_query)
    contract_id = int(cursor.fetchone()[0]) 
    if (buyCont):
        expDate = 'NULL'
        amount_paid = 10.99
    else:
        expDate = f" DATE '{(datetime.today()+ relativedelta(months=1)).strftime('%Y-%m-%d')}'"
        amount_paid = 5.99
    foo = f'''INSERT INTO CONTRACT (MEDIA_ID, ACCOUNT_ID, CONTRACT_ID, CONTRACT_DATE, EXPIRY_DATE, AMOUNT_PAID)
    VALUES ({media_id}, {account_id}, '{contract_id}', DATE '{datetime.today().strftime('%Y-%m-%d')}', {expDate}, {amount_paid})
    '''
    print(foo)
    cursor.execute(foo)

    connection.commit()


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
tinyFont = font.Font(family="Yu Gothic UI semibold", size=9)
smallFont = font.Font(family="Yu Gothic UI semibold", size=10)
headerFont = font.Font(family="Yu Gothic UI semibold", size=25)
buttonFont = font.Font(family="Yu Gothic UI semibold", size=15)

drawMediaPage(window, cursor, 1)
# drawReview(window)

window.mainloop()