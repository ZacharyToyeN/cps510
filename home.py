from cred import *
import tkinter as tk
from tkinter import font
from PIL import ImageTk
import oracledb

def drawMenu(window: tk.Tk, cursor: oracledb.Cursor):
    headerFont = font.Font(family="Yu Gothic UI semibold", size=18)
    buttonFont = font.Font(family="Yu Gothic UI semibold", size=12)

    menuBox = tk.Canvas(window, width=140, height=720, bg="grey", highlightbackground="grey")
    menuBox.pack(side="left",fill="y", anchor="w", padx=0, pady=0)

    menuText = tk.Label(window, text="≡ MENU", width=9, height=1, font=headerFont, bg="grey", pady=5)
    menuText.place(x=0, y=10)
    
    mediaB = tk.Button(window, text="MEDIA", command=lambda: drawMedia(window, cursor, '''SELECT * FROM MEDIA'''), width=12, height=2, font=buttonFont)
    mediaB.place(x=12, y=65)
    
    libraryB = tk.Button(window, text="LIBRARY", command=lambda: drawLibrary(window, cursor, account_id=15), width=12, height=2, font=buttonFont)
    libraryB.place(x=12, y=145)
    from account import drawAccount
    accountB = tk.Button(window, text="ACCOUNT", command=lambda: drawAccount(window, cursor), width=12, height=2, font=buttonFont)
    accountB.place(x=12, y=225)


def drawMedia(window: tk.Tk, cursor: oracledb.Cursor, MEDIA_FILTER: str):
    headerFont = font.Font(family="Yu Gothic UI semibold", size=15)
    buttonFont = font.Font(family="Yu Gothic UI semibold", size=5)

    for widget in window.winfo_children():
        widget.destroy()
    drawMenu(window, cursor)

    mediaBox = tk.Canvas(window, width=1140, height=720)
    mediaBox.pack(side="left", fill="both", expand=True)

    moviePoster = ImageTk.PhotoImage(file="movie poster.png")
    tvPoster = ImageTk.PhotoImage(file="tv poster.png")

    scrollbar = tk.Scrollbar(window, orient="vertical", command=mediaBox.yview)
    scrollbar.pack(side="right", fill="y")

    mediaBox.configure(yscrollcommand=scrollbar.set)

    frame = tk.Frame(mediaBox)
    mediaBox.create_window((0, 0), window=frame, anchor="nw")

    frame.bind(
        "<Configure>",
        lambda e: mediaBox.configure(scrollregion=mediaBox.bbox("all"))
    )

    cursor.execute(MEDIA_FILTER)
    mediaList = cursor.fetchall()
    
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
            mediaBut = tk.Button(frame, image=moviePoster)
            mediaBut.image = moviePoster
        else:
            mediaBut = tk.Button(frame, image=tvPoster)
            mediaBut.image = tvPoster

        mediaBut.grid(row=rowNum, column=colNum, padx=10, pady=10)

    
def drawLibrary(window: tk.Tk, cursor, account_id: int):
    library_media_filter = f'''
SELECT c.MEDIA_ID, a.USERNAME AS "Customer", m.TITLE AS "Title",
       c.CONTRACT_DATE AS "Date", c.EXPIRY_DATE AS "Expires", c.AMOUNT_PAID AS "Paid ($)"
FROM CONTRACT c
JOIN ACCOUNT a ON a.ACCOUNT_ID = c.ACCOUNT_ID
JOIN MEDIA m ON m.MEDIA_ID = c.MEDIA_ID
WHERE a.ACCOUNT_ID = {account_id}
ORDER BY c.CONTRACT_DATE
'''
    drawMedia(window, cursor, library_media_filter)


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
    window.title("CPS510 Project - Movie Database")
    window.geometry("1330x720")

    # for library:
    home_media_filter = '''SELECT * FROM MEDIA'''

    # drawMedia(window, cursor, home_media_filter)
    drawLibrary(window, cursor, 1)

    window.mainloop()

