# CPS510 - Python Connection to Oracle 23ai
# Equivalent to Java JDBC connection and SELECT example




# STEP 1: Install the Oracle Python library
# Open Command Prompt and run:
#
#    pip install oracledb
#    In Windows CMD, type py -m pip install oracledb in the same folder
#
# STEP 2: Replace YOUR_USERNAME and YOUR_PASSWORD
#         with your Oracle database credentials.
#
# STEP 3: Run the program:
#
#     python PythonConnectionTest.py
from cred import *
import oracledb
import tkinter as tk
import dropT
import createT
import popT
import queryT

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




# Create a cursor (similar to JDBC Statement/ResultSet)
cursor = connection.cursor()
# cursor.execute("SELECT * FROM ACCOUNT")
# print(cursor.fetchall())

window = tk.Tk()
window.title("CPS510 Project - Movie Database")
window.geometry("700x600")

label = tk.Label(window, text="Movie database SQL GUI - Assignment 9")
label.pack()

outputText = tk.Text(window)
outputText.pack()
# BUTTONS
dropB = tk.Button(window, text="Drop Tables", command=lambda: dropT.dropT(cursor, connection,outputText))
dropB.pack()

createB = tk.Button(window, text="Create Tables", command=lambda: createT.createT(cursor, connection,outputText))
createB.pack()

popB = tk.Button(window, text="Populate Tables", command=lambda: popT.popT(cursor, connection,outputText))
popB.pack()

queryB = tk.Button(window, text="Query Tables", command=lambda: queryT.queryT(cursor, connection,outputText))
queryB.pack()

query2B = tk.Button(window, text="Query Tables 2", command=lambda: queryT.queryT2(cursor, connection,outputText))
query2B.pack()

viewB = tk.Button(window, text="View Tables", command=lambda: queryT.viewT(cursor, connection,outputText))
viewB.pack()

leaveB = tk.Button(window, text="Leave", command=window.destroy)
leaveB.pack()


window.mainloop()
print("tkinter window closed")

# Close cursor and connection
cursor.close()
connection.close()
print("\nDatabase connection closed.")

# NOTES:
#
# Java JDBC                         Python
# ------------------------------------------------
# DriverManager.getConnection()     oracledb.connect()
# Connection                       connection
# Statement                        cursor
# executeQuery()                   cursor.execute()
# ResultSet                        cursor (iteration)
# rs.next()                        for row in cursor
# rs.getString(1)                  row[0]
# rs.getInt(2)                     row[1]
#
# The cursor executes SQL and retrieves query results.
#
# Python-oracledb uses Thin mode by default.
# No Oracle JDBC JAR file is required.
#
# For the school database, connect to TMU VPN
# if accessing it from outside the university network.
