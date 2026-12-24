
from bs4 import BeautifulSoup
import pandas as pd
import requests
import re
import time
from pathlib import Path

# --------------------------------
# 1. SESSION CONFIGURATION
# --------------------------------

session = requests.Session()

session.headers.update({
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    )
})

BASE_URL = "https://www.flipkart.com/search"

all_products = []
seen_ids = set()

# --------------------------------
# 2. FETCH FIRST PAGE
# --------------------------------

response = session.get(
    BASE_URL,
    params={
        "q": "laptops under 1 lakh",
        "page": 1,
        "augment": "false"
    },
    timeout=15
)

response.raise_for_status()

soup = BeautifulSoup(response.text, "lxml")

# Extract total search results
page_text = soup.get_text(" ", strip=True)

match = re.search(
    r"Showing\s+([\d,]+)\s*[–-]\s*([\d,]+)\s+of\s+([\d,]+)\s+results",
    page_text,
    re.IGNORECASE
)

if not match:
    raise ValueError("Could not identify the total search results.")

start = int(match.group(1).replace(",", ""))
end = int(match.group(2).replace(",", ""))
total_results = int(match.group(3).replace(",", ""))

page_size = end - start + 1

if page_size <= 0:
    raise ValueError("Invalid page size detected.")

total_pages = (total_results + page_size - 1) // page_size

print("Total results:", total_results)
print("Products per page:", page_size)
print("Total pages:", total_pages)

# --------------------------------
# 3. SCRAPE ALL VALID PAGES
# --------------------------------

for page_num in range(1, total_pages + 1):

    if page_num == 1:
        current_soup = soup

    else:
        response = session.get(
            BASE_URL,
            params={
                "q": "laptops under 1 lakh",
                "page": page_num,
                "augment": "false"
            },
            timeout=15
        )

        response.raise_for_status()

        current_soup = BeautifulSoup(
            response.text,
            "lxml"
        )

    names = current_soup.select("div.RG5Slk")

    if not names:
        print(f"No products found on page {page_num}")
        break

    page_count = 0

    for name_tag in names:

        card = name_tag.find_parent(
            attrs={"data-id": True}
        )

        if card is None:
            continue

        product_id = card.get("data-id")

        if product_id in seen_ids:
            continue

        product_name = name_tag.get_text(strip=True)

        price_tag = card.select_one(
            "div.hZ3P6w.DeU9vF"
        )

        review_tag = card.select_one(
            "div.MKiFS6"
        )

        specifications = card.select("li.DTBslk")

        product = {
            "Product ID": product_id,
            "Product Name": product_name,
            "Price": (
                price_tag.get_text(strip=True)
                if price_tag else None
            ),
            "Reviews": (
                review_tag.get_text(strip=True)
                if review_tag else None
            ),
            "Specifications": " | ".join(
                item.get_text(strip=True)
                for item in specifications
            ),
            "Page": page_num
        }

        all_products.append(product)
        seen_ids.add(product_id)

        page_count += 1

    print(
        f"Page {page_num}/{total_pages} | "
        f"Names: {len(names)} | "
        f"New products: {page_count} | "
        f"Total collected: {len(all_products)}"
    )

    time.sleep(1.5)

# --------------------------------
# 4. SAVE DATA
# --------------------------------

df = pd.DataFrame(all_products)

if not df.empty:

    Path("data").mkdir(exist_ok=True)

    df = df.fillna("Not Available")

    df.to_csv(
        "data/Day81.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("\nScraping completed!")
    print("Total unique products:", len(df))
    print("\nFirst five records:")
    print(df.head())

else:
    print("No products collected.")


import sqlite3

con = sqlite3.connect("data/Day81.db")
cur = con.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS movie (title TEXT,year INTEGER,score FLOAT)")
res = cur.execute("SELECT name FROM sqlite_master WHERE type = 'table'")
a_1 = res.fetchall()
print(a_1)
res_1 = cur.execute("""
    INSERT INTO movie VALUES
    ('spider man',2002,8.2),
    ('iron man',2016,8.3)
""")
con.commit()
res_2 = cur.execute("SELECT score FROM movie")
res_3 = cur.fetchall()
print(res_3)
data = [
    ("captain america",2017,8.1),
    ("thor",2018,8.0),
    ("venom",2019,8.1)
]
con.executemany("INSERT INTO movie VALUES(?,?,?)",data)
con.commit()
for i in cur.execute("SELECT * FROM movie ORDER BY year"):
    print(i)



cur = con.cursor()
con.execute("""CREATE TABLE IF NOT EXISTS todo
    (id INTEGER PRIMARY KEY ,
    task TEXT,
    date TEXT,
    status TEXT)
    """
             )
request = con.commit()
request_2 = cur.execute(
    "INSERT INTO todo",
    "VALUES(1,'python','23-12-2026','ongoing')"
)
request = con.execute(
    """
    SELECT * FROM todo
    """
)
con.commit()
print("Row inserted : ",request.rowcount)
print(request)
request_1 = con.execute(
    """
    SELECT * FROM todo
    """
)
request = request_1.fetchone()
print(request)
con.close()
