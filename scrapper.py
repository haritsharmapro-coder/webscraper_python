import os
import requests
from bs4 import BeautifulSoup
import mysql.connector
import re
from dotenv import load_dotenv
load_dotenv()
url=input("Please enter the url")

response = requests.get(url)
soup=BeautifulSoup(response.text,'html.parser')
names=soup.find_all("article",class_="product_pod")

db=mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)
cursor=db.cursor()
for name in names :
    product=name.h3.a["title"]
    pricename=name.find("p",class_="price_color").text.strip()
    price = float(re.sub(r"[^\d.]", "", pricename))
    cursor.execute("INSERT INTO TESTING (product,prices) values(%s,%s)" ,(product,price))   

db.commit()
print("Data Saved")



    