from author import create_author, get_author, count_author, find_country, avg_year_book_of_author, who_has_most_books
from book import (create_book,
                  create_catalog,
                  get_cat, get_books,
                  count_catalog,
                  find_oldest_book,
                  find_newest_book,
                  books_over_2000,
                  find_oldest_book_of_catalog,
                  find_newest_book_of_catalog)

def start_project():
    while True:
        answer = int(input("""
0 exit
1 create catalog
2 create author
3 create book
4 get books
5 count catalog
6 count author's books
7 find oldest book
8 find newest book
9 find books of a specific country
10 find books over 2000
11 find_oldest_book_of_catalog
12 find_newest_book_of_catalog
13 avg_year_book_of_author
14 who_has_most_books
choose: """))
        if answer == 0:
            break
        elif answer == 1:
            name = input("Catalog nomi: ")
            create_catalog(name)
        elif answer == 2:
            name = input('Ismi: ')
            country = input(f"{name} davlati: ")
            create_author(name, country)
        elif answer == 3:
            title = input('Kitob nomi: ')
            get_cat()
            catalog_id = int(input(f"{title} janr id: "))
            get_author()
            author_id = int(input(f"{title} muallifi id: "))
            year = int(input(f"{title} yili: "))
            create_book(title, catalog_id, author_id, year)
        elif answer == 4:
            get_books()
        elif answer == 5:
            count_catalog()
        elif answer == 6:
            count_author()
        elif answer == 7:
            find_oldest_book()
        elif answer == 8:
            find_newest_book()
        elif answer == 9:
            country = input('Which country: ')
            find_country(country)
        elif answer == 10:
            books_over_2000()
        elif answer == 11:
            find_oldest_book_of_catalog()
        elif answer == 12:
            find_newest_book_of_catalog()
        elif answer == 13:
            avg_year_book_of_author()
        elif answer == 14:
            who_has_most_books()
start_project()