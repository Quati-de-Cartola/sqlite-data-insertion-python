import sqlite3

def connect_database(name):
    conn = sqlite3.connect(name)
    return conn

def create_tables(connection):
    cursor = connection.cursor()

    cursor.execute('''CREATE TABLE IF NOT EXISTS Products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            in_stock INTEGER NOT NULL
        )''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS Customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL
        )''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS Orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            order_date TEXT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES Customers(id),
            FOREIGN KEY (product_id) REFERENCES Products(id)
        )''')
    connection.commit()
    cursor.close()

def insert_data(connection):
    cursor = connection.cursor()

    products = [
        ('Notebook', 2999.99, 10),
        ('Smartphone', 1929.99, 10),
        ('Tablet', 888.22, 30)]
    customers = [
        ('Bob', 'bob@example.com'),
        ('Alice', 'alice@example.com'),
        ('Vitor', 'vitor.bryan.santos@gmail.com')]
    orders = [
        (1, 1, 1, '2024-06-15'),
        (2, 2, 1, '2024-06-16'),
        (3, 1, 3, '2024-06-23')]

    # Insert multiple records
    cursor.executemany('INSERT INTO Products (name, price, in_stock) VALUES (?, ?, ?)', products)
    cursor.executemany('INSERT INTO Customers (name, email) VALUES (?, ?)', customers)
    cursor.executemany('INSERT INTO Orders (customer_id, product_id, quantity, order_date) VALUES (?, ?, ?, ?)', orders)

    connection.commit()
    cursor.close()

if __name__ == '__main__':
    my_conn = connect_database('database/populate.db')
    create_tables(my_conn)
    insert_data(my_conn)
    my_conn.close()