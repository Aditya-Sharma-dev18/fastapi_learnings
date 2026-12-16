from sqlalchemy.orm import sessionmaker,declarative_base
from sqlalchemy import create_engine
engine=create_engine('sqlite:///database.db', echo=True,autocommit=False,autoflush=False)
sessionlocal=sessionmaker(bind=engine,max_overflow=10, pool_size=5,pool_pre_ping=True)

class Base(declarative_base()):
    pass


def get_db():
    db=sessionlocal()
    try:
        yield db
    finally:
        db.close()
        