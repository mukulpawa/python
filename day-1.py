import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="admin",
  database="student"
)

mycursor = mydb.cursor()

#mycursor.execute("CREATE TABLE customers2 (name VARCHAR(255), address VARCHAR(255))")
#mycursor.execute("CREATE TABLE customers2 (name VARCHAR(255), address VARCHAR(255))")
mycursor.execute("DESC customers2")
for x in mycursor:
  print(x)
sql = "INSERT INTO customers (name, address) VALUES (%s, %s)"
val = ("John1", "Highway 2122")
mycursor.execute(sql, val)
mydb.commit()
mycursor.execute("INSERT INTO customers VALUES ('pawansuresh','delhi')")

mydb.commit()

print(mycursor.rowcount, "record inserted.")
mycursor.execute("select * from customers")
for x in mycursor:
  print(x)