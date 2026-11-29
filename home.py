import tkinter as tk
from PIL import ImageTk
import oracledb

def drawMenu(window: tk.Tk):
    menuBox = tk.Canvas(window, width=140, height=720, bg="grey")
    menuBox.pack(side="left",fill="y",expand=True,anchor="nw")

    menuText = tk.Label(window, text="≡ MENU", width=10, height=1, font=("bold", "17"), bg="grey")
    menuText.place(x=2, y=10)
    
    mediaB = tk.Button(window, text="MEDIA", command=lambda: drawMedia(window), width=15, height=5)
    mediaB.place(x=15, y=50)
    
    libraryB = tk.Button(window, text="LIBRARY", command=lambda: drawMedia(window), width=15, height=5)
    libraryB.place(x=15, y=150)
    
    accountB = tk.Button(window, text="ACCOUNT", command=lambda: drawMedia(window), width=15, height=5)
    accountB.place(x=15, y=250)


def drawMedia(window: tk.Tk, cursor, MEDIA_FILTER):
    for widget in window.winfo_children():
        widget.destroy()

    drawMenu(window)
    menu = tk.Canvas(window, width=1140, height=720)
    menu.pack(side="left", fill="both", expand=True)

    moviePoster = ImageTk.PhotoImage(file="movie poster.png")
    tvPoster = ImageTk.PhotoImage(file="tv poster.png")

    scrollbar = tk.Scrollbar(window, orient="vertical", command=menu.yview)
    scrollbar.pack(side="right", fill="y")

    menu.configure(yscrollcommand=scrollbar.set)

    frame = tk.Frame(menu)
    menu.create_window((0, 0), window=frame, anchor="nw")

    frame.bind(
        "<Configure>",
        lambda e: menu.configure(scrollregion=menu.bbox("all"))
    )

    cursor.execute(MEDIA_FILTER)
    
    for i,media in enumerate(cursor.fetchall()):
        mediaPerRow = 7
        rowNum = int(i / mediaPerRow)
        colNum = i % mediaPerRow
        if media[2] == "MOVIE":
            mediaBut = tk.Button(frame, image=moviePoster)
            mediaBut.image = moviePoster
        else:
            mediaBut = tk.Button(frame, image=tvPoster)
            mediaBut.image = tvPoster

        mediaBut.grid(row=rowNum, column=colNum, padx=10, pady=10)

    
def drawLibrary(window: tk.Tk, cursor, account_id: int):
    library_media_filter = f'''
SELECT a.USERNAME AS "Customer", m.TITLE AS "Title",
       c.CONTRACT_DATE AS "Date", c.EXPIRY_DATE AS "Expires", c.AMOUNT_PAID AS "Paid ($)"
FROM CONTRACT c
JOIN ACCOUNT a ON a.ACCOUNT_ID = c.ACCOUNT_ID
JOIN MEDIA m ON m.MEDIA_ID = c.MEDIA_ID
WHERE a.ACCOUNT_ID = {account_id}
ORDER BY c.CONTRACT_DATE
'''
    drawMedia(window, cursor, library_media_filter)

try:
    # Connect to TMU Oracle Database
    connection = oracledb.connect(
        user="password",
        password="username",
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

