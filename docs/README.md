# Web Scraper Project

This project scrapes quotes from **https://quotes.toscrape.com** using Python,
`requests`, and `BeautifulSoup` and saves them into a structured CSV file.

## Folder Structure

- `main.py` — Entry point to run the scraper
- `src/web_scraper.py` — Scraping logic
- `data/` — Output CSV file will be saved here
- `docs/README.md` — This documentation

## How to Run

1. Create and activate a virtual environment (optional but recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/macOS
   venv\Scripts\activate    # Windows
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the scraper:

   ```bash
   python main.py
   ```

4. Check the `data/quotes.csv` file for the scraped data.
