
import pymysql
# User Credentials
host = 'localhost'
user = 'root'
password = 'super123'
database = 'student_management'
port = 3308

connection = pymysql.connect(
    host=host,
    user=user,
    password=password,
    database=database,
    port=port
)
print("Connected successfully")

