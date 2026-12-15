import requests
import json

# MockAPI Books endpoint
API_URL = "https://6b0a64aead1cde812113d19e.mockapi.io/books"


# GET: Retrieve all books
def get_books():
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()

        books = response.json()

        print("\n===== BOOKSTORE INVENTORY =====")
        print(json.dumps(books, indent=4))
        print("Status Code:", response.status_code)

    except requests.exceptions.RequestException as error:
        print("GET Error:", error)


# POST: Add a new book
def add_book():
    new_book = {
        "title": "The Power of Now",
        "author": "Eckhart Tolle",
        "rating": "9"
    }

    try:
        response = requests.post(
            API_URL,
            json=new_book,
            timeout=10
        )
        response.raise_for_status()

        print("\n===== NEW BOOK ADDED =====")
        print(json.dumps(response.json(), indent=4))
        print("Status Code:", response.status_code)

    except requests.exceptions.RequestException as error:
        print("POST Error:", error)


# PUT: Update an existing book
def update_book(book_id):
    updated_book = {
        "title": "The 48 Laws of Power",
        "author": "Robert Greene",
        "rating": "9"
    }

    try:
        response = requests.put(
            f"{API_URL}/{book_id}",
            json=updated_book,
            timeout=10
        )
        response.raise_for_status()

        print("\n===== BOOK UPDATED =====")
        print(json.dumps(response.json(), indent=4))
        print("Status Code:", response.status_code)

    except requests.exceptions.RequestException as error:
        print("PUT Error:", error)


# DELETE: Remove an existing book
def delete_book(book_id):
    try:
        response = requests.delete(
            f"{API_URL}/{book_id}",
            timeout=10
        )
        response.raise_for_status()

        print("\n===== BOOK DELETED =====")
        print("Deleted Book ID:", book_id)
        print("Status Code:", response.status_code)

    except requests.exceptions.RequestException as error:
        print("DELETE Error:", error)


# Verify whether a book has been deleted
def verify_deleted_book(book_id):
    try:
        response = requests.get(
            f"{API_URL}/{book_id}",
            timeout=10
        )

        print("\n===== DELETE VERIFICATION =====")
        print("Status Code:", response.status_code)

        if response.status_code == 404:
            print("Confirmed: Book successfully deleted.")
        elif response.status_code == 200:
            print("The book still exists.")
        else:
            print("Unexpected response:", response.text)

    except requests.exceptions.RequestException as error:
        print("Verification Error:", error)


# Main program
if __name__ == "__main__":

    print("===== BOOKSTORE API TEST =====")

    # GET: Retrieve all books
    get_books()

    # POST: Add a new book
    # add_book()

    # PUT: Update book ID 2
    # update_book("2")

    # DELETE: Delete book ID 5
    # delete_book("5")