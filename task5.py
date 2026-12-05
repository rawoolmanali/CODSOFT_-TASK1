import requests
import pandas as pd
from bs4 import BeautifulSoup

# Website URL
url = "https://books.toscrape.com/"

# Send request to website
response = requests.get(url, timeout=15)

# Check website response
response.raise_for_status()

# Extract webpage content
soup = BeautifulSoup(response.text, "html.parser")

# Find all books
books = soup.find_all("article", class_="product_pod")

# Store extracted data
book_data = []

for book in books:

    # Extract book title
    title = book.h3.a["title"]

    # Extract price
    price = book.find("p", class_="price_color").text

    # Extract availability
    availability = book.find(
        "p", class_="instock availability"
    ).text.strip()

    # Extract rating
    rating = book.find("p", class_="star-rating")["class"][1]

    # Add information
    book_data.append({
        "Title": title,
        "Price": price,
        "Availability": availability,
        "Rating": rating
    })

# Convert data into DataFrame
df = pd.DataFrame(book_data)

# Display extracted data
print("Extracted Book Data:")
print(df)

# Save data into CSV
df.to_csv("books_data.csv", index=False)

print("\nTotal Books Extracted:", len(df))
print("\nData saved successfully!")
print("\nTask 5 Web Data Extraction Completed Successfully!")