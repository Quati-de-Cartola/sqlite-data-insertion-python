import sqlite3 as connector
from data_insertion_tables.models.person_class import Person

# Opening the connection and acquiring a cursor
conn = connector.connect('../database/data.db')
cursor = conn.cursor()

# Creating a Person object
joseph = Person('12345678902', 'Joseph', '2006-11-02', True)

# Executing a command with named query parameters
query = '''
    INSERT INTO Person (cpf, name, birth_date, has_glasses)
    VALUES (:cpf, :name, :birth_date, :has_glasses)
'''
cursor.execute(query,{
    "cpf": joseph.cpf,
    "name": joseph.name,
    "birth_date": joseph.birth_date,
    "has_glasses": joseph.has_glasses,})
conn.commit()

# Closing the connection
cursor.close()
conn.close()