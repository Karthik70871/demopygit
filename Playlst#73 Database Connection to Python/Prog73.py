



#Postgre SQL
import psycopg2

# connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    user="postgres",     # default PostgreSQL username
    password="Abcd@123",     # your PostgreSQL password
    database="student"   # your database name
)

# create a cursor
cur = conn.cursor()

# execute SQL query
cur.execute("SELECT * FROM student")

# fetch all rows
result = cur.fetchall()

# print each record
for row in result:
    print(row)

# close connection
cur.close()
conn.close()




# My SQL
# import mysql.connector
# mydb=mysql.connector.connect(host="localhost",user="root",passwd="1234",database="telusko")
# mycursor=mydb.cursor()
# mycursor.execute("select * from student")
# result=mycursor.fetchall()

# for i in result:
#     print(i)