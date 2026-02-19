import pandas as pd
pd.set_option("display.max_columns", None)


def load_data():
        csv_data = pd.read_csv("books.csv", 
                    dtype= {"TITLE": str, "AUTHOR": str, "ISBN": str, "GENRE": str, "YEAR": str, "STATUS": str})
        return csv_data

def main():
    data = load_data()
    menu = input('''1. Add New Book

2. Display All Books

3. Search Books

4. Update Book Status

5. Delete Book

6. Exit
                
Enter a number (1-6) for the options above: ''')

    while menu != "6":
        if menu == "1":
            book_title = input("\nEnter the TITLE of the book: ")
            if data["TITLE"].str.contains(book_title.title()).any():
                print("\nERROR: Book already exists.\n")
                pass
            else:
                book_author = input("Enter the AUTHOR'S name: ")
                book_isbn = input("Enter the book's ISBN: ")
                if data["ISBN"].str.contains(book_isbn).any():
                    print("\nERROR: ISBN already exists.\n")
                    print("---STARTING OVER---")
                    continue
                if not book_isbn.isnumeric():
                    print("\nERROR: ISBN contains Alphabets.\n")
                    print("---STARTING OVER---")
                    continue
                book_genre = input("Enter the book's GENRE: ")
                book_year = input("Enter the book's YEAR: ")
                book_status = input("Enter the book's STATUS: ")
                book_status = book_status.upper()
                if book_status not in ["READ", "UNREAD"]:
                    print("\nERROR: Status can only be READ/UNREAD.\n")
                    print("---STARTING OVER---")
                    continue
                data.loc[len(data)] = [book_title, book_author, book_isbn, book_genre, book_year, book_status]
                data.to_csv("books.csv", index=False)
                print("\nYour New Book has been added.\n")
                print("\n---- Returning Back to Main Menu ----\n")


        elif menu == "2":
            print(data.to_string(index=False))

        elif menu == "3":
            search_key = input('''Enter any of the Lettered options below:
T - Search by Title
A - Search by Author
G - Search by Genre: 
Q - Quit Search: '''
    )       
            if search_key.lower().strip() == "t":
                search_title = input("Enter the TITLE you are searching for: ").title()
                print(data.query("TITLE.str.contains(@search_title)").to_string(index=False))
            if search_key.lower().strip() == "a":
                search_title = input("Enter the name of the AUTHOR you are searching for: ").title()
                print(data.query("AUTHOR.str.contains(@search_title)").to_string(index=False))
            if search_key.lower().strip() == "g":
                search_title = input("Enter the GENRE you are searching for: ").title()
                print(data.query("GENRE.str.contains(@search_title)").to_string(index=False))
            else:
                pass
        
        elif menu == "4":
            search_isbn = input("Enter the ISBN you are searching for: ").strip()
            isbn_status = data.query("ISBN == @search_isbn")["STATUS"]
            if isbn_status.any():
                print(f"Current status of this book is {isbn_status.iloc[0]}")
                change = input("Would you like to change the status? (Yes/No): ")

                if isbn_status.iloc[0] == "READ":
                    value = "UNREAD"
                else:
                    value = "READ"

                if change[0].lower() == "y":
                    data.loc[data["ISBN"] == search_isbn, ["STATUS"]] = value
                    data.to_csv("books.csv", index=False)
                    print("STATUS successfully updated!")
                else:
                    print("Update aborted.")
                    pass
            else:
                print("No Record Found for ISBN")
                pass

        elif menu == "5":
            search_isbn = input("Enter the ISBN you are searching for: ").strip()
            DEL_ROW = data.query("ISBN == @search_isbn")
            print(DEL_ROW)
            delete = input("Would you like to DELETE this record? (YES / NO): ")
            if delete == "YES":
                row_index = DEL_ROW.index[0]
                data = data.drop(index=row_index)
                data.to_csv("books.csv", index=False)
                print("RECORD DELETED SUCCESSFULLY!")
            else:
                print("DELETION ABORTED...")


        menu = input('''1. Add New Book

2. Display All Books

3. Search Books

4. Update Book Status

5. Delete Book

6. Exit
                
Enter a number (1-6) for the options above: ''')

    print("Program has exited")


if __name__ == "__main__":
    main()