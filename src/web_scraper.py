import os
import csv
from typing import Optional, List, Dict

import requests
from bs4 import BeautifulSoup


BASE_URL = "https://quotes.toscrape.com"


def fetch_page(url: str) -> str:
    """Fetch a single page and return its HTML text."""
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text


def parse_quotes(html: str) -> List[Dict[str, str]]:
    """Parse quotes, authors and tags from a page's HTML."""
    soup = BeautifulSoup(html, "html.parser")
    quote_blocks = soup.find_all("div", class_="quote")

    results = []

    for block in quote_blocks:
        text_el = block.find("span", class_="text")
        author_el = block.find("small", class_="author")
        tag_els = block.find_all("a", class_="tag")

        text = text_el.get_text(strip=True) if text_el else ""
        author = author_el.get_text(strip=True) if author_el else ""
        tags = ", ".join(tag.get_text(strip=True) for tag in tag_els)

        if text and author:
            results.append(
                {
                    "text": text,
                    "author": author,
                    "tags": tags,
                }
            )

    return results


def scrape_quotes(output_dir: Optional[str] = None) -> str:
    """
    Scrape all quotes from quotes.toscrape.com into a CSV file.
    Returns the path to the created CSV file.
    """
    if output_dir is None:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        output_dir = os.path.abspath(os.path.join(script_dir, "..", "data"))

    os.makedirs(output_dir, exist_ok=True)
    csv_path = os.path.join(output_dir, "quotes.csv")

    all_quotes = []
    page = 1

    while True:
        page_url = f"{BASE_URL}/page/{page}/"
        try:
            html = fetch_page(page_url)
        except requests.HTTPError as exc:
            if exc.response is not None and exc.response.status_code == 404:
                break  # No more pages
            else:
                raise  # Other errors must be raised

        page_quotes = parse_quotes(html)

        if not page_quotes:
            break

        all_quotes.extend(page_quotes)
        page += 1

    # Write to CSV file
    with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["text", "author", "tags"])
        writer.writeheader()
        writer.writerows(all_quotes)

    return csv_path


if __name__ == "__main__":
    path = scrape_quotes()
    print(f"Scraping completed! Data saved to: {path}")
