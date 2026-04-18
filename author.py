from db import get_connection

def create_author(name, country):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
        insert into author(name, country) values(%s,%s)''', (name,country))
    connection.commit()
    connection.close()
    print(f"{name} authori yaratildi")

def get_author():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    select * from author''')
    data = cursor.fetchall()
    for d in data:
        print(f"ID: {d[0]}, author: {d[1]}")

def count_author():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    select a.name, count(b.author_id) from author a
    inner join book b on b.author_id = a.id
    group by a.name, b.author_id''')
    data = cursor.fetchall()
    print(' --- NAME | NUMBER --- ')
    for d in data:
        print(f"{d[0]} | {d[1]}")

def find_country(country):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(f'''
    select b.title from book b inner join author a on b.author_id = a.id where a.country = %s'''),(country,)
    data = cursor.fetchall()
    for d in data:
        print(d)

def avg_year_book_of_author():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    select a.name, avg(published_year) from author a
    inner join book b on b.author_id = a.id
    group by a.name
    ''')
    data = cursor.fetchall()
    print(" --- NAME | MEAN YEAR --- ")
    for d in data:
        print(f"{d[0]} | {round(d[1])}")

def who_has_most_books():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    select a.name, count(b.id) from author a inner join book b on a.id = b.author_id group by a.name''')
    data = cursor.fetchall()
    for d in data:
        print(f"{d[0]} has the most books with {d[1]}")