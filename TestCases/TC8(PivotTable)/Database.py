from sqlalchemy import create_engine,URL

#MySQL Database Details

url=URL.create(
    drivername='mysql+pymysql',
    username='root',
    password='Aditya@1990',
    host='localhost',
    port=3306,
    database='testcases'
)


#create database conncection
engine=create_engine(url)


#test Connection
try:
 with engine.connect() as connection:
    print("Connection to the database is successful!")

except Exception as e:
    print("Error occurred while connecting to the database:", str(e))

