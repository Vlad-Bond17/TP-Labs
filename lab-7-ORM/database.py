from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
 
DATABASE_URL = (
    "mssql+pyodbc://@localhost/ORM_Lab"
    "?driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
    "&TrustServerCertificate=yes"
)
 
engine = create_engine(DATABASE_URL,echo=False)
Base = declarative_base()
Session = sessionmaker(bind=engine)