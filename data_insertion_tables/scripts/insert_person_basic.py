import sqlite3 as connector

# Connection Opening and Acquiring a Cursor
conne = connector.connect('../database/data.db')
cursor = conne.cursor()

# Command Execution
comm = '''
    INSERT INTO Person (cpf, name, birth_date, has_glasses)
    VALUES (12345678900, 'Bryan', '2007-01-18', 1);
'''
cursor.execute(comm)

conne.commit()

# Closing the Connection
cursor.close()
conne.close()