import tkinter as tk

def drawHome(window: tk.Tk):
    menu = tk.Canvas(window,
                    width=1280, height=720)
    menu.pack(anchor="nw")

    menuBox = menu.create_rectangle(0, 0, 140, 720, outline="black", fill="grey")
    menuText = tk.Label(window, text="≡ MENU", width=10, height=1, font=("bold", "17"), bg="grey")
    menuText.place(x=2, y=10)
    mediaB = tk.Button(window, text="MEDIA", command=lambda: drawHome(window), width=15, height=5)
    mediaB.place(x=15, y=50)
    libraryB = tk.Button(window, text="LIBRARY", command=lambda: drawHome(window), width=15, height=5)
    libraryB.place(x=15, y=150)
    accountB = tk.Button(window, text="ACCOUNT", command=lambda: drawHome(window), width=15, height=5)
    accountB.place(x=15, y=250)
    

window = tk.Tk()
window.title("CPS510 Project - Movie Database")
window.geometry("1280x720")

drawHome(window)

window.mainloop()

