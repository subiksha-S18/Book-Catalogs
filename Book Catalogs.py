book_catalog = []
book_categories = set()
def show_menu():
    print("\n===== BOOK CATALOG MENU =====")
    print("1. Add Book")
    print("2. View All Books")
    print("3. Search Book by Title")
    print("4. View All Categories")
    print("5. Exit")
    print("=============================")
def add_book():
    title = input("Enter book title: ").title()
    author = input("Enter author name: ").title()
    year = int(input("Enter publication year: "))
    category = input("Enter category: ").title()
    
    # Use a tuple to store unchangeable book info (title, author)
    book_info = (title, author)
    
    # Dictionary to store all details
    book = {
        "info": book_info,
        "year": year,
        "category": category
    }
    
    # Add to catalog
    book_catalog.append(book)
    
    # Add to category set
    book_categories.add(category)
    
    print(f"\n Book '{title}' added successfully!")

# Function to view all books
def view_books():
    if len(book_catalog) == 0:
        print("\n No books found in catalog.")
    else:
        print("\n List of Books:")
        for i, book in enumerate(book_catalog, start=1):
            info = book["info"]
            print(f"{i}. {info[0]} by {info[1]} ({book['year']}) - Category: {book['category']}")

# Function to search for a book by title
def search_book():
    search_title = input("Enter book title to search: ").title()
    found = False
    
    for book in book_catalog:
        if book["info"][0] == search_title:
            print(f"\n Found: {book['info'][0]} by {book['info'][1]}, {book['year']} - {book['category']}")
            found = True
            break
    
    if not found:
        print("\n Book not found in catalog.")

# Function to view all categories
def view_categories():
    if len(book_categories) == 0:
        print("\n No categories available.")
    else:
        print("\n Available Categories:")
        for cat in book_categories:
            print(f"- {cat}")

# Main program loop
while True:
    show_menu()
    choice = input("Enter your choice (1-5): ")
    
    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        view_categories()
    elif choice == "5":
        print("\n Exiting Book Catalog System. Goodbye!")
        break
    else:
        print("\n Invalid choice. Please try again.")