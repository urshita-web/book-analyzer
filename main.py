from collections import Counter

# =========================================
#        📚 BOOK ANALYZER PROGRAM
#          Made by Urshita Roy
# =========================================

def show_banner():
    print("=" * 45)
    print("📚 BOOK ANALYZER")
    print("Made by Urshita Roy")
    print("=" * 45)


# Sample data (you can edit this)
books = [
    {
        "title": "The Alchemist",
        "author": "Paulo Coelho",
        "rating": 4.5,
        "description": "A journey of self discovery and dreams."
    },
    {
        "title": "Atomic Habits",
        "author": "James Clear",
        "rating": 4.8,
        "description": "Build good habits and break bad ones effectively."
    },
    {
        "title": "1984",
        "author": "George Orwell",
        "rating": 4.6,
        "description": "A dystopian future with surveillance and control."
    }
]


# Function to calculate average rating
def average_rating(book_list):
    if not book_list:
        return 0
    total = sum(book["rating"] for book in book_list)
    return total / len(book_list)


# Function to get most common words
def common_words(book_list, n=5):
    words = []
    for book in book_list:
        words.extend(book["description"].lower().split())
    return Counter(words).most_common(n)


# Function to sort books by rating
def sort_by_rating(book_list, descending=True):
    return sorted(book_list, key=lambda x: x["rating"], reverse=descending)


# Main function
def main():
    show_banner()

    print("\n📊 Book Analysis\n")

    # Average rating
    avg = average_rating(books)
    print(f"⭐ Average Rating: {avg:.2f}")

    # Common words
    print("\n🔍 Most Common Words:")
    for word, count in common_words(books):
        print(f"{word}: {count}")

    # Sorted books
    print("\n📚 Books Sorted by Rating:")
    for book in sort_by_rating(books):
        print(f"{book['title']} ({book['rating']}) by {book['author']}")


# Run the program
if __name__ == "__main__":
    main()
