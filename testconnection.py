from config.database import engine

try:
    connection = engine.connect()

    print("Database Connected Successfullyy")

    connection.close()

except Exception as e:
    print("Connection Failed")
    print(e)