import csv
from bs4 import BeautifulSoup as bs
import requests


csv_file = open("taliawajid.csv", 'w')
csv_writer = csv.writer(csv_file)

def initcsv():
    csv_writer.writerow(['product_title', 'formatted_link','ingredients'])

def details(formatted_link, product_title):

    response = requests.get(formatted_link)
    html = response.content
    soup = bs(html, "lxml")

    details = soup.find("div", class_="tab-content")

    title = details.find("div", class_="tab-pane").text

    """The ingredient index uses .find to get the index of when the word Ingredients: first appears. 
    This number is then stored in the variable"""
    ingredient_index = title.find("Ingredients:")
    ingredient_index = ingredient_index + 12
    """
    12 is added here so that the actual word ingredients and the colon, are not included in the data written to the csv
    """
    print(title[ingredient_index:-1])
    """We can now get the ingredients by indexing from the number we got earlier to -1, 
    which is the very last element in the description"""
    ingredients = title[ingredient_index:-1]

    csv_writer.writerow([product_title, formatted_link, ingredients])

def closeFile():
    csv_file.close()



