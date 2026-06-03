from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import time
from sqlalchemy import create_engine
DATABASE_URL = "postgresql://admin:admin123@postgres:5432/learning"


engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

import time
from sqlalchemy import create_engine

DATABASE_URL = "postgresql://admin:admin123@postgres:5432/learning"

for i in range(10):
    try:
        engine = create_engine(DATABASE_URL)
        conn = engine.connect()
        conn.close()
        print("DB connected")
        break
    except Exception as e:
        print("DB not ready, retrying...", e)
        time.sleep(3)