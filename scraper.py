import os
import json
from firecrawl import Firecrawl

# Initialize Firecrawl with your API key
# Get a free key at: https://firecrawl.link/ashraf-dsouky
api_key = os.getenv("FIRECRAWL_API_KEY", "fc-YOUR_API_KEY")
app = Firecrawl(api_key=api_key)

# Example Alibaba architectural product URL
target_url = "https://alibaba.com"


def scrape_supplier_page(url: str):
    print(f"Scraping product data from: {url}")
    result = app.scrape(url, formats=["markdown"])

    output_file = "alibaba_output.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2, default=str)

    print(f"Success! Structured data saved to {output_file}")

if __name__ == "__main__":
    scrape_supplier_page(target_url)
