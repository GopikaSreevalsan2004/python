import sqlite3
connection=sqlite3.connect("Gopika.db")
cursor=connection.cursor()

cursor.execute("""
             CREATE TABLE IF NOT EXISTS student (
             id INTEGER PRIMARY KEY AUTOINCREMENT,            
             name VARCHAR(20)NOT NULL,
             age INTEGER,
             gender VARCHAR(50),
             phone_no VARCHAR(10)UNIQUE,
             address TEXT)""")
# cursor.execute("""
# insert INTO student("name","age","gender","phone_no","address")VALUES
#                ("Sudhev",18,"male",8976034681,"samanya dhinak rajasthan")
#                """)           
cursor.execute("SELECT*FROM student")
row=cursor.fetchall()
for row in row:
    print(row)
connection.commit()
connection.close()
