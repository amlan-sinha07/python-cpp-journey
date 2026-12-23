
from bs4 import BeautifulSoup
import requests

session = requests.Session()

session.headers.update({
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    )
})

for page_num in [40, 41, 42, 43]:

    response = session.get(
        "https://www.flipkart.com/search",
        params={
            "q": "laptops under 1 lakh",
            "page": page_num
        },
        timeout=15
    )

    soup = BeautifulSoup(response.text, "lxml")

    names = soup.select("div.RG5Slk")
    data_ids = soup.select("[data-id]")

    body_text = (
        soup.body.get_text(" ", strip=True)
        if soup.body else ""
    )

    print("\n", "=" * 55)
    print("PAGE:", page_num)
    print("STATUS:", response.status_code)
    print("HTML LENGTH:", len(response.text))
    print("NAME ELEMENTS:", len(names))
    print("DATA-ID ELEMENTS:", len(data_ids))
    print("PAGE TITLE:",
          soup.title.get_text(strip=True) if soup.title else "Missing")

    print("\nPAGE TEXT:")
    print(body_text[:1200])

    with open(
        f"debug_page_{page_num}.html",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(response.text)
