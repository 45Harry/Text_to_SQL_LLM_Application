import sqlite3


## Connect to SQlite
connection = sqlite3.connect('students.db')


# Create a cursor object to inset record, create table

cursor = connection.cursor()


## Create the table
table_info = """

CREATE TABLE STUDENT(
NAME VARCHAR(30),
CLASS VARCHAR(20),
SECTION VARCHAR(25));


"""


cursor.execute(table_info)


cursor.execute("""INSERT INTO STUDENT values('Harry','Data Science','A')""")
cursor.execute("""INSERT INTO STUDENT values('Mohan','Data Science','B')""")
cursor.execute("""INSERT INTO STUDENT values('Avihi','Data Science','A')""")
cursor.execute("""INSERT INTO STUDENT values('Bipin','Django','A')""")
cursor.execute("""INSERT INTO STUDENT values('Rohini','Data Science','B')""")
cursor.execute("""INSERT INTO STUDENT values('Anjali','Data Analyst','A')""")
cursor.execute("""INSERT INTO STUDENT values('Sangita','QA','A')""")

## Display all the records

print("The inserted records are:")
data = cursor.execute("SELECT * FROM STUDENT")
for row in data:
    print(row)


## Commit your changes in the database
connection.commit()
connection.close()