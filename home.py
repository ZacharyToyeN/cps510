import tkinter as tk
from PIL import ImageTk
import oracledb

def drawHome(window: tk.Tk, cursor):
    for widget in window.winfo_children():
        widget.destroy()

    menuBox = tk.Canvas(window, width=140, height=720, bg="grey")
    menuBox.pack(side="left",fill="y",expand=True,anchor="nw")

    menu = tk.Canvas(window, width=1140, height=720)
    menu.pack(side="left", fill="both", expand=True)
    
    menuText = tk.Label(window, text="≡ MENU", width=10, height=1, font=("bold", "17"), bg="grey")
    menuText.place(x=2, y=10)
    
    mediaB = tk.Button(window, text="MEDIA", command=lambda: drawHome(window), width=15, height=5)
    mediaB.place(x=15, y=50)
    
    libraryB = tk.Button(window, text="LIBRARY", command=lambda: drawHome(window), width=15, height=5)
    libraryB.place(x=15, y=150)
    
    accountB = tk.Button(window, text="ACCOUNT", command=lambda: drawHome(window), width=15, height=5)
    accountB.place(x=15, y=250)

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

    cursor.execute('''SELECT * FROM MEDIA''')
    
    for media in cursor.fetchall():
        media_id = int(media[0])
        mediaPerRow = 7
        rowNum = int(media_id / mediaPerRow)
        colNum = media_id % mediaPerRow
        if media[2] == "MOVIE":
            mediaBut = tk.Button(frame, image=moviePoster)
            # mediaBut.place(x=x0, y=y0)
            mediaBut.image = moviePoster
        else:
            mediaBut = tk.Button(frame, image=tvPoster)
            mediaBut.image = tvPoster

        mediaBut.grid(row=rowNum, column=colNum, padx=10, pady=10)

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

drawHome(window, cursor)

window.mainloop()

