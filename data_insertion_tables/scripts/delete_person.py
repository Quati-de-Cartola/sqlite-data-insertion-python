import sqlite3 as connector

# Opening the connection and acquiring a cursor
conn = connector.connect('../database/data.db')
conn.execute("PRAGMA foreign_keys = ON") # foreign keys
cursor = conn.cursor()

# Commands definitions
query = '''
    DELETE FROM Person WHERE cpf= 12345678901;
'''
cursor.execute(query)

conn.commit()

# Closing the connection
cursor.close()
conn.close()