import csv
from bs4 import BeautifulSoup as bs
import requests
from detailscrape import detailPage, closeFile, initcsv
# The Base URL for Mielle organics that contains a list of hair products
url = f"https://mielleorganics.com/collections/hair"
response = requests.get(url)
html = response.content
soup = bs(html, "lxml")


"""
The for loop defines a variable called product, which searches for a div with a classname of one-fourth
This is a classname that is unique to the listed products
"""
initcsv()

for product in soup.find_all("div", class_="one-fourth"):
    product_title = product.find("span", class_="title").text
    link = product.find("a", class_="product-info__caption")['href']

    """
    The link above is not complete, because it has the domain missing. We can add this with either an f string or string concatenation
    
    This link is used to access the detail page which actually contains the ingredients for each product 
    """
    formatted_links = f"https://mielleorganics.com/{link}"
    print(formatted_links)

    new_url = formatted_links
    new_response = requests.get(new_url)
    new_html = new_response.content
    new_soup = bs(html,"lxml")

    """
    The ingredients are contained in a detail page(link obtained above). The code for that is written ina function in a separate file.
    This function is imported and called below
    """
    detailPage(formatted_links, product_title)
closeFile()




