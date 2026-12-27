from sqlalchemy import create_engine


# BEGIN (write your solution here)
def create_db_engine(db_url):
    engine = create_engine(db_url)
    return engine

# END
