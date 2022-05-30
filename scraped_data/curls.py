import csv
from bs4 import BeautifulSoup as bs
import requests
from detail_curls import details, initcsv, closeFile

url = f"https://curls.com/collections/all"
response = requests.get(url)
html = response.content
soup = bs(html, "lxml")

initcsv()

for product in soup.find_all("div", class_="product-block"):
    title = product.find("span", class_="title").text
    link = product.find("a", class_="caption")['href']
    formated_link = link.split("/")
    joined_link = formated_link[-1]
    split_link = f"https://curls.com/products/{joined_link}"
    print("link", split_link)

    details(split_link, title)

closeFile()

