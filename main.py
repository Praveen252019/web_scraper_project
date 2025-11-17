from src.web_scraper import scrape_quotes

if __name__ == "__main__":
    csv_path = scrape_quotes()
    print(f"Scraping completed! Data saved to: {csv_path}")
