from sqlalchemy import create_engine,URL,text

def get_database_connection():
# Create a database connection using SQLAlchemy
# MySQL credentials
    useraname = "root"
    password = "Aditya@1990"
    host = "localhost"
    port = "3306"
    database = "testcases"

# Create database connection URL
    connection_url= URL.create(
    drivername="mysql+pymysql",
    username=useraname,
    password=password,
    host=host,
    port=port,  
    database=database    
    )


 # Create SQLAlchemy engine
    engine=create_engine(connection_url) 

    return engine 



if __name__ == "__main__":
 
    try:
     
     engine=get_database_connection()
     print("Database connection established successfully!")
     with engine.connect() as connection:
        
        result=connection.execute(text("SELECT DATABASE()"))
        print("Connected successfully!")
        print("Database:", result.scalar())
     
     engine.dispose()
    
    except Exception as e:
       
       print("Error occurred while connecting to the database:", str(e))
       print("Database connection failed!")