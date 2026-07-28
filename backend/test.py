from app.database import engine

conn = engine.connect()
print("Connected Successfully!")
conn.close()