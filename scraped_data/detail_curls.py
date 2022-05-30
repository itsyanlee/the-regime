import csv
from bs4 import BeautifulSoup as bs
import requests


csv_file = open("curls.csv", 'w')
csv_writer = csv.writer(csv_file)

def initcsv():
    csv_writer.writerow(['title', 'link','ingredients'])

def details(split_link, title):
    response = requests.get(split_link)
    html = response.content
    soup = bs(html, "lxml")

    ingredients = soup.find("span", class_="metafield-multi_line_text_field").text
    ingredients[10:-1]
    print("ingredients", ingredients.text)

    csv_writer.writerow([title, split_link, ingredients])
    



def closeFile():
    csv_file.close()

