import mysql.connector
connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="Vampire"
)
cursor=connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS vampires(id INT PRIMARY KEY AUTO_INCREMENT,name VARCHAR(50)NOT NULL,
               age INT,
               gender VARCHAR(50),
               blood_group VARCHAR(10)UNIQUE )
               """)

connection.commit()
connection.close()