
from bs4 import BeautifulSoup
import requests
from collections import Counter

session = requests.Session()

session.headers.update({
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    )
})

for page_num in [1, 2, 3, 42]:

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

    records = []

    for name_tag in names:

        card = name_tag.find_parent(
            attrs={"data-id": True}
        )

        if card:
            records.append({
                "id": card.get("data-id"),
                "name": name_tag.get_text(strip=True)
            })

    ids = [item["id"] for item in records]
    counts = Counter(ids)

    print("\n" + "=" * 50)
    print("REQUESTED PAGE:", page_num)
    print("STATUS CODE:", response.status_code)
    print("FINAL URL:", response.url)
    print(
        "PAGE TITLE:",
        soup.title.get_text(strip=True) if soup.title else "Missing"
    )
    print("NAME ELEMENTS:", len(names))
    print("UNIQUE PRODUCT IDs:", len(set(ids)))

    print("\nFIRST 5 PRODUCTS:")

    for item in records[:5]:
        print(item["id"], "|", item["name"])

    duplicates = {
        product_id: count
        for product_id, count in counts.items()
        if count > 1
    }

    print("\nDUPLICATE IDs ON THIS PAGE:", duplicates)

    with open(
        f"debug_page_{page_num}.html",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(response.text)
