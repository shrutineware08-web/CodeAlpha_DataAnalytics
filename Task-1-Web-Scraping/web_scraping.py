import requests
from  bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)

print("Website Status Code:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

print(soup.title.text)
books = soup.find_all("article", class_="product_pod")

print("Total Books Found:", len(books))
for book in books:
    title = book.h3.a["title"]
    print(title)
    import csv

with open("books.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["Book Name", "Price", "Availability"])

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        availability = book.find("p", class_="instock availability").text.strip()

        writer.writerow([title, price, availability])

print("Data saved successfully in books.csv") 