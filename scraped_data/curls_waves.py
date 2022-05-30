import csv
from bs4 import BeautifulSoup as bs
import requests
from curls_waves_detailpage import details, closeFile, initcsv

page = 1
"""
A simple way to scrape multiple webpages using an f string and a counter variable
"""
initcsv()
while page != 2:
    url = f"https://naturalhair.org/collections/curls-waves-naturals?page={page}"
    response = requests.get(url)
    html = response.content
    soup = bs(html, "lxml")
    for product in soup.find_all("div", class_="product-layout"):
        product_title = product.find("h4", class_="title-product").text
        link = product.find("a", class_="product-name")['href']
        # Formatting the links because they are incomplete when obtained
        formatted_link = f"https://naturalhair.org/collections/curls-waves-naturals/{link}"
        print("Title", product_title)
        print("link", link)

        """Created a details function to scrape the detail page 
        once the title has been obtained and the URL has been formatted properly. 
        These are then passed in as arguments to the function
        """

        details(formatted_link, product_title)
        page += 1
"""A function defined in the detail page scraper"""
closeFile()
