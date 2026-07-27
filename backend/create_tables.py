from app.database import Base, engine
from app.models import User

print("Tables before:", Base.metadata.tables.keys())

Base.metadata.create_all(bind=engine)

print("Tables after:", Base.metadata.tables.keys())
print("Done")