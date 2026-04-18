from db import get_connection

def create_catalog(name):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    insert into catalog(name) values(%s)''',(name,))
    connection.commit()
    connection.close()
    print(f"{name} catalogi yaratildi")

def create_book(title, cat, auth, year):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    insert into book(title, catalog_id, author_id, published_year) values(%s,%s,%s,%s)''',
                   (title, cat, auth, year,))
    connection.commit()
    connection.close()
    print(f"{title} kitobi yaratildi")

def get_cat():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    select * from catalog''')
    data = cursor.fetchall()
    for d in data:
        print(f"ID: {d[0]}, title: {d[1]}")

def get_books():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    select b.id, b.title, c.name, a.name, b.published_year from book b
    inner join catalog c on c.id = b.catalog_id
    inner join author a on a.id = b.author_id''')
    data = cursor.fetchall()
    print('BOOKS')
    print(' --- ID | TITLE | GENRE | AUTHOR | YEAR --- ')
    for d in data:
        print(f"{d[0]} | {d[1]} | {d[2]} | {d[3]} | {d[4]}")

def count_catalog():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    select c.name, count(b.catalog_id) from book b
    inner join catalog c on c.id = b.catalog_id
    group by c.name, b.catalog_id''')
    data = cursor.fetchall()
    print(' --- NAME | NUMBER --- ')
    for d in data:
        print(f"{d[0]} | {d[1]}")

def find_oldest_book():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    select title, published_year from book ORDER BY published_year ASC LIMIT 1''')
    data = cursor.fetchall()
    print(' --- NAME | YEAR --- ')
    for d in data:
        print(f"{d[0]} | {d[1]}")

def find_newest_book():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    select title, published_year from book ORDER BY published_year DESC LIMIT 1''')
    data = cursor.fetchall()
    print(' --- NAME | YEAR --- ')
    for d in data:
        print(f"{d[0]} | {d[1]}")

def books_over_2000():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''select title from book where published_year > 2000''')
    data = cursor.fetchall()
    for d in data:
        print(d[0])

def find_oldest_book_of_catalog():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    select c.name, min(b.published_year) from book b 
    join catalog c on b.catalog_id = c.id  group by c.name''')
    data = cursor.fetchall()
    print(' --- NAME | YEAR --- ')
    for d in data:
        print(f"{d[0]} | {d[1]}")

def find_newest_book_of_catalog():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    select c.name, max(b.published_year) from book b     
    join catalog c on b.catalog_id = c.id group by c.name''')
    data = cursor.fetchall()
    print(' --- NAME | YEAR --- ')
    for d in data:
        print(f"{d[0]} | {d[1]}")