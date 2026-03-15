import sqlite3 as connector
from data_insertion_tables.models.person_class import Person

# Opening the connection and acquiring a cursor
conn = connector.connect('../database/data.db')
cursor = conn.cursor()

# Creating a Person object
person = Person(12345678901, 'Mary', '2009-02-11', 0)

# Executing a command with positional query parameters
query = '''
    INSERT INTO Person (cpf, name, birth_date, has_glasses)
    VALUES (?, ?, ?, ?)
'''
cursor.execute(query,
   (
    person.cpf,
    person.name,
    person.birth_date,
    person.has_glasses)
)

conn.commit()

# Closing the connection
cursor.close()
conn.close()