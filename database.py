from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL="postgresql+psycopg2://postgres:Admin@localhost:5432/aboba"

engine=create_engine(
    DATABASE_URL,echo=True
)
Session=sessionmaker(bind=engine,autoflush=False)
print("Engine created")