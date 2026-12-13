from bs4 import BeautifulSoup
import pandas
import requests
import datetime as dt
import time

import re

Product_name=[]
Prices=[]
Reviews=[]
RAM = []
ROM = []

for page_num in range(1,6):
    url="https://www.flipkart.com/search?q=mobile%20under%2050000&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off&page="+str(page_num)
    r = requests.get(url,timeout=5)

    soup = BeautifulSoup(r.text,"lxml")
    box=soup.find("div",class_="QSCKDh dLgFEE")

    name=box.find_all("div",class_="RG5Slk")
    if name is None:
        print(page_num)
    for i in name :
        name_=i.text
        Product_name.append(name_)
    print(Product_name)

    name_1=box.find_all("div",class_="hZ3P6w DeU9vF")
    for i in range(len(name)):
        if i < len(name_1):
            Prices.append(name_1[i].get_text(strip=True))
        else:
            Prices.append(None)
    print(Prices)

  

    specifications = box.find_all("li", class_="DTBslk")

    print("Total specifications:", len(specifications))

    for i in specifications:

        text = i.get_text(" ", strip=True)

        match = re.search(
            r"(\d+)\s*GB\s*RAM.*?(\d+)\s*GB\s*ROM",
            text,
            re.IGNORECASE
        )

        if match:
            RAM.append(match.group(1) + " GB")
            ROM.append(match.group(2) + " GB")

    print("RAM:", RAM)
    print("ROM:", ROM)

    print("RAM count:", len(RAM))
    print("ROM count:", len(ROM))
    reviews=box.find_all("div",class_="MKiFS6")
    for i in reviews:
        name_4=i.text
        Reviews.append(name_4)
    print(Reviews)
    print(
        f"page: {page_num} | "
        f"names: {len(name)} | "
        f"prices: {len(Prices)} | "
        f"reviews: {len(Reviews)} | "
    )
if page_num == 4:
    print("\n--- ALL PRODUCT NAMES ---")
    for item in name:
        print(item.get_text(strip=True))

    print("\n--- ALL PRICE ELEMENTS CONTAINING ₹ ---")
    for item in box.find_all(string=re.compile("₹")):
        print(
            item.strip(),
            "| Parent:", item.parent.name,
        ) 

print("Product names:", len(Product_name))
print("Prices:", len(Prices))
print("Reviews:", len(Reviews))

df = pandas.DataFrame({
    "Product name": Product_name,
    "Prices": Prices,
    "RAM": RAM,
    "ROM": ROM,
    "Reviews": Reviews
})
df["Prices"]=df["Prices"].fillna("Not Available")
df.to_csv("data/Day77.csv",index=False)

pattern = r"[A-Z]+illingham"

text = '''
From today's featured article
During their 1995–96 season, Gillingham F.C. competed in the Football League Third Division. It was the 64th season
in which Gillingham competed in the Football League. After months of financial difficulties, new chairman Paul
Scally had purchased the club for a nominal fee and signed many new players. Gillingham began the season strongly
with four consecutive wins. They finished in second place in the Third Division, gaining promotion to the
Second Division. Gillingham reached the third round of the FA Cup, but were eliminated at the earliest stage of
both the Football League Cup and the Football League Trophy. The team played 54 competitive matches, winning 
24, drawing 20, and losing 10. Gillingham's top goalscorer was Leo Fortune-West. Goalkeeper Jim Stannard played
the most games, being absent for only one of the team's matches. He kept 29 clean sheets and conceded only 20 
goals. The highest attendance recorded at the club's home ground, Priestfield Stadium, was 10,595, for a game 
against promotion rivals Preston North End.'''

# match = re.search(pattern , text)
matches = re.finditer(pattern , text)
for match in matches:
    print(match)
    print(match.span())
    print(type(match.span()))
    print(text[match.span()[0]:match.span()[1]])

d = datetime.date(2016,11,24)
delta = dt.timedelta(
    days=50,
    seconds=27,
    microseconds=6,
    milliseconds=29000,
    minutes=5,
    hours=8,
    weeks=2
)
print(
    delta
)
d = dt.timedelta(
    microseconds= -1
)
print(
    d.days,
    d.seconds,
    d.microseconds
)
print(d)
def pretty_timedelta(td):
    if td.days > 0 :
        return str(td)
    return f'-({-td!s})'
d1 = dt.timedelta(
    hours= -1
)
print(str(d1))
print(pretty_timedelta(d1))
duration = dt.timedelta(
    seconds=147852369
)
print(
    duration.days," days ",
    duration.seconds," seconds"
)
print(duration.total_seconds())