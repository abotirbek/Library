from author import (create_author,
                    get_author,
                    count_books_of_every_author,
                    find_books_in_country,
                    avg_published_year_of_book_of_author,
                    who_has_most_books,
                    who_has_no_books,
                    author_quantity_in_each_country,
                    get_author_books)
from book import (create_book,
                  create_catalog,
                  get_cat, get_books,
                  count_catalog,
                  find_oldest_book,
                  find_newest_book,
                  books_over_2000,
                  find_oldest_book_of_catalog,
                  find_newest_book_of_catalog,
                  get_catalogs_without_book,
                  book_quantity_in_each_country,
                  get_specific_letter,
                  avg_year_of_each_catalog,
                  get_3_newest_books,
                  get_3_oldest_books)

def start_project():
    while True:
        answer = int(input("""
0. exit |  1. Create Category  |  2. Create Author  |  3. Create Book
=====================================================================
= 4. All Books                    | 11. Oldest book of category     =
= 7. Oldest Book                  | 12. Newest book of category     =
= 8. Newest Book                  | 15. Categories without books    =
= 21. 3 Newest Books              | 5. Category quantity            =
= 22. 3 Oldest Books              | 20. Avg. pub. year per category =
= 19. Books by title letters      | ---------------------------------
= 10. Books published after 2000  | 16. Authors without books       =
----------------------------------| 14. Author with most books      =
= 9. Books by specific country    | 6. Book quantity per Author     =
= 17. Author quantity per country | 23. Books by specific author    =
= 18. Book quantity per country   | 13. Avg. pub. year per author   =
---------------------------------------------------------------------
choose: """))
        match answer:
            case 0: break
            case 1:
                name = input("Catalog nomi: ")
                create_catalog(name)
            case 2:
                name = input('Ismi: ')
                country = input(f"{name} davlati: ")
                create_author(name, country)
            case 3:
                title = input('Kitob nomi: ')
                get_cat()
                catalog_id = int(input(f"{title} janr id: "))
                get_author()
                author_id = int(input(f"{title} muallifi id: "))
                year = int(input(f"{title} yili: "))
                create_book(title, catalog_id, author_id, year)
            case 4: get_books()
            case 5: count_catalog()
            case 6: count_books_of_every_author()
            case 7: find_oldest_book()
            case 8: find_newest_book()
            case 9:
                country = input('Which country: ')
                find_books_in_country(country)
            case 10: books_over_2000()
            case 11: find_oldest_book_of_catalog()
            case 12: find_newest_book_of_catalog()
            case 13: avg_published_year_of_book_of_author()
            case 14: who_has_most_books()
            case 15: get_catalogs_without_book()
            case 16: who_has_no_books()
            case 17: author_quantity_in_each_country()
            case 18: book_quantity_in_each_country()
            case 19:
                letter = input('Enter characters: ')
                get_specific_letter(letter)
            case 20: avg_year_of_each_catalog()
            case 21: get_3_newest_books()
            case 22: get_3_oldest_books()
            case 23:
                author = input('Author name: ')
                get_author_books(author)
start_project()