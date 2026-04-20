from db import get_connection

def create_author(name, country):
    cursor = get_connection().cursor()
    cursor.execute('''
        insert into author(name, country) values(%s,%s)''', (name,country))
    connection.commit()
    connection.close()
    print(f"The Author \"{name}\" has been Created")

def get_author():
    cursor = get_connection().cursor()
    cursor.execute('''
    select * from author''')
    data = cursor.fetchall()
    print(' --- ID | AUTHOR NAME ---')
    for d in data:
        print(f"      {d[0]} | {d[1]}")

def count_books_of_every_author():
    cursor = get_connection().cursor()
    cursor.execute('''
    select a.name, count(b.author_id) from author a
    inner join book b on b.author_id = a.id
    group by a.name, b.author_id''')
    data = cursor.fetchall()
    print(' --- NAME | NUMBER --- ')
    for d in data:
        print(f"{d[0]} | {d[1]}")

def find_books_in_country(country):
    cursor = get_connection().cursor()
    cursor.execute(f'''
    select b.title from book b inner join author a on b.author_id = a.id where a.country = %s''',(country,))
    data = cursor.fetchall()
    print(f" --- ALL BOOKS IN {country} --- ")
    num = 0
    for d in data:
        num += 1
        print(f"{num}. {d[0]}")

def avg_published_year_of_book_of_author():
    cursor = get_connection().cursor()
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
    cursor = get_connection().cursor()
    cursor.execute('''
    select a.name, count(b.id) as book_num from book b
    inner join author a on b.author_id = a.id
    group by a.name order by book_num desc limit 1''')
    data = cursor.fetchall()
    print(' --- NAME | MOST BOOKS --- ')
    for d in data:
        print(f"{d[0]} | {d[1]}")

def who_has_no_books():
    cursor = get_connection().cursor()
    cursor.execute('''
    select a.id, a.name from author a left join book b on b.author_id = a.id where b.id is null''')
    data = cursor.fetchall()
    print(' --- ID | NAME --- ')
    for d in data:
        print(f"      {d[0]} | {d[1]}")

def author_quantity_in_each_country():
    cursor = get_connection().cursor()
    cursor.execute('''
    select count(id), country from author group by country''')
    data = cursor.fetchall()
    print(" --- ID | COUNTRY --- ")
    for d in data:
        print(f"{d[0]} | {d[1]}")

def get_author_books(author):
    cursor = get_connection().cursor()
    cursor.execute('''
    select a.name, b.title, b.published_year from book b 
    inner join author a on b.author_id = a.id where a.name = %s''',(author,))
    data = cursor.fetchall()
    for d in data:
        print(f"{d[0]} | {d[1]} | {d[2]}")