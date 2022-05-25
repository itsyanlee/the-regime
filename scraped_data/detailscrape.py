import csv
from bs4 import BeautifulSoup as bs
import requests

csv_file = open("products.csv", 'w')
csv_writer = csv.writer(csv_file)
item = 1
def detailPage(formatted_links, title):

    csv_writer.writerow(['title', 'formatted_links','ingredients'])


    response = requests.get(formatted_links)
    html = response.content
    soup = bs(html, "lxml")

    details = soup.find("div", class_="two-fifths")

    title = details.find("div", class_="rte").text

    split_title = title.split(" ")
    # print(title.find("Ingredients"))
    # ingredient_index = title.find("Ingredients")

    ingredient_index = title.find("Water")
    print(ingredient_index)
    print(title[ingredient_index:-1])
    ingredients = title[ingredient_index:-1]

    csv_writer.writerow([title, formatted_links, ingredients])

    # print(split_title.index("Ingredients"))

def closeFile():
    csv_file.close()
