from sqlalchemy import create_engine

def get_connection():
    username = 'root'
    password = 'Aditya1990'
    host = 'localhost'
    port = '3306'
    database = 'testcases'


    engine = create_engine(f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}")

    return engine