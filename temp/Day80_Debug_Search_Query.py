
from bs4 import BeautifulSoup
import requests
import re

session = requests.Session()

session.headers.update({
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    )
})

test_pages = [1, 2, 3, 40, 41, 42, 43]

for page_num in test_pages:

    response = session.get(
        "https://www.flipkart.com/search",
        params={
            "q": "laptops under 1 lakh",
            "page": page_num,
            "augment": "false"
        },
        timeout=15
    )

    soup = BeautifulSoup(response.text, "lxml")

    names = soup.select("div.RG5Slk")

    body_text = (
        soup.body.get_text(" ", strip=True)
        if soup.body else ""
    )

    showing = re.search(
        r"Showing.{0,180}",
        body_text,
        re.IGNORECASE
    )

    print("\n" + "=" * 50)
    print("PAGE:", page_num)
    print("STATUS:", response.status_code)
    print("FINAL URL:", response.url)
    print("PRODUCT NAMES:", len(names))

    print(
        "SEARCH RESULTS:",
        showing.group(0) if showing else "Not found"
    )

    if names:
        print("\nFIRST 3 PRODUCTS:")

        for item in names[:3]:
            print(item.get_text(strip=True))
