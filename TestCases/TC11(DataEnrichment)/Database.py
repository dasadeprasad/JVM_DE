from sqlalchemy import create_engine

def get_connection():

    engine = create_engine(
        "mysql+pymysql://root:Aditya%401990@localhost/data_enrichment"
    )

    return engine