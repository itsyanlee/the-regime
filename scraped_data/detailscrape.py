import csv
from bs4 import BeautifulSoup as bs
import requests

csv_file = open("products.csv", 'w')
csv_writer = csv.writer(csv_file)
item = 1

def initcsv():
    csv_writer.writerow(['product_title', 'formatted_links','ingredients'])


def detailPage(formatted_links, product_title):
    response = requests.get(formatted_links)
    html = response.content
    soup = bs(html, "lxml")


    details = soup.find("div", class_="two-fifths")

    title = details.find("div", class_="rte").text

    """Finding the index(a number) of when the word Water appears. Notice that water is usually the first ingredient"""
    ingredient_index = title.find("Water")
    print(ingredient_index)

    print(title[ingredient_index:-1])
    """With the index now obtained and stored in a variable, we can now get the ingredients by indexing from 
    that number to -1 which is the last element in the div"""
    ingredients = title[ingredient_index:-1]

    csv_writer.writerow([product_title, formatted_links, ingredients])
    print(product_title)
    print(formatted_links)
    print(ingredients)

    # print(split_title.index("Ingredients"))


def closeFile():
    csv_file.close()
