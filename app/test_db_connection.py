from database import engine
from sqlalchemy import text

try:
    with engine.connect() as connection: #Tries to open a MySQL session
        result = connection.execute(text("SELECT 1"))
        print("Connection successful")
        print("Result: ", result.scalar()) # Should print 1
except Exception as e:
    print("Connection failed")
    print("Error: ", e)