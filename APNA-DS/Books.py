class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.reviews = []

    # Add a new review
    def add_review(self, review):
        self.reviews.append(review)

    # Count reviews
    def count_reviews(self):
        return len(self.reviews)

    # Display all reviews
    def display_reviews(self):
        for review in self.reviews:
            print(review)


# Create an object
book = Book("The Alchemist", "Paulo Coelho")

# Add reviews
book.add_review("Excellent book!")
book.add_review("Very inspiring.")
book.add_review("Interesting story.")

# Display book details
print("Title:", book.title)
print("Author:", book.author)
print("Total Reviews:", book.count_reviews())

print("All Reviews:")
book.display_reviews()