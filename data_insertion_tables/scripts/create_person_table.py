import sqlite3 as connector

# Connection Opening and Acquiring a Cursor
conne = connector.connect('../database/data.db')
cursor = conne.cursor()

# Command Execution
comm = '''
    CREATE TABLE IF NOT EXISTS Person (cpf, name, birth_date, has_glasses)
'''
cursor.execute(comm)

conne.commit()

# Closing the Connection
cursor.close()
conne.close()