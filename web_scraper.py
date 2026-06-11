import requests
from bs4 import BeautifulSoup
import csv

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

with open("books_data.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)

    writer.writerow(["Title", "Price", "Rating"])

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text.encode("latin1").decode("utf-8")

        rating = book.find("p", class_="star-rating")["class"][1]

        writer.writerow([title, price, rating])

        print(f"📖 Title : {title}")
        print(f"💰 Price : {price}")
        print(f"⭐ Rating: {rating}")
        print("-" * 50)

print("\n✅ Data saved successfully in books_data.csv")