from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine


engine = create_engine("postgresql://postgres:Sy%40ed123@localhost:5432/FastApi")

session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
