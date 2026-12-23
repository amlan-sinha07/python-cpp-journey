
from bs4 import BeautifulSoup
import requests
from collections import defaultdict

session = requests.Session()

session.headers.update({
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    )
})

all_seen = set()

for page_num in range(1, 6):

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

    page_products = defaultdict(list)

    for name_tag in names:

        card = name_tag.find_parent(
            attrs={"data-id": True}
        )

        if card:
            product_id = card.get("data-id")
            product_name = name_tag.get_text(strip=True)

            page_products[product_id].append(product_name)

    page_ids = set(page_products)

    duplicates = {
        pid: products
        for pid, products in page_products.items()
        if len(products) > 1
    }

    overlap = page_ids.intersection(all_seen)
    new_ids = page_ids.difference(all_seen)

    print("\n", "=" * 55)
    print("PAGE:", page_num)
    print("Name elements:", len(names))
    print("Unique IDs:", len(page_ids))
    print("Duplicates on current page:", len(duplicates))
    print("Previously seen IDs:", len(overlap))
    print("New unique IDs:", len(new_ids))

    if duplicates:
        print("\nDuplicate IDs:")
        for pid, products in duplicates.items():
            print(pid, products)

    if overlap:
        print("\nPreviously collected products:")
        for pid in overlap:
            print(pid, page_products[pid][0])

    all_seen.update(page_ids)

print("\nTotal unique products:", len(all_seen))
