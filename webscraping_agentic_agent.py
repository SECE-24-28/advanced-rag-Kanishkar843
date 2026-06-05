"""
Web Scraping Agentic Agent
===========================
An agentic web scraping tool that crawls the Sri Eshwar College of Engineering (SECE) website,
extracts all internal links, cleans them, and scrapes page content for further processing.

Dependencies:
    pip install requests beautifulsoup4 pandas tqdm lxml
"""

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import json
from tqdm import tqdm

# ====================
# Configuration
# ====================
BASE_URL = "https://sece.ac.in/"


# ====================
# Step 1: Verify Connection
# ====================
def verify_connection(url):
    """Check if the target URL is reachable."""
    response = requests.get(url)
    print(f"Status Code: {response.status_code}")
    return response.status_code == 200


# ====================
# Step 2: Parse Homepage & Extract Title
# ====================
def get_page_soup(url):
    """Fetch a URL and return a BeautifulSoup object."""
    html = requests.get(url).text
    soup = BeautifulSoup(html, "html.parser")
    return soup


# ====================
# Step 3: Extract All Internal Links
# ====================
def extract_links(soup, base_url):
    """Extract all internal links from the parsed HTML."""
    links = set()

    for tag in soup.find_all("a", href=True):
        full_url = urljoin(base_url, tag["href"])

        if "sece.ac.in" in full_url:
            links.add(full_url)

    print(f"Total Links: {len(links)}")
    return links


# ====================
# Step 4: Clean Links
# ====================
def clean_links(links):
    """Remove anchors, filter out non-main domain URLs and file downloads."""
    clean = set()

    for url in links:
        # Remove anchors
        url = url.split('#')[0]

        # Keep only main domain
        if urlparse(url).netloc != "sece.ac.in":
            continue

        # Skip file downloads
        if any(url.lower().endswith(ext) for ext in [
            ".pdf", ".jpg", ".jpeg", ".png", ".gif",
            ".zip", ".doc", ".docx", ".ppt", ".pptx"
        ]):
            continue

        clean.add(url)

    print(f"Clean URLs: {len(clean)}")
    return clean


# ====================
# Step 5: Scrape Individual Page
# ====================
def scrape_page(url):
    """Scrape the title and text content from a single page."""
    try:
        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            return None

        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.text.strip() if soup.title else ""

        text = soup.get_text(separator=" ", strip=True)

        return {
            "url": url,
            "title": title,
            "content": text
        }

    except Exception as e:
        print(f"Error: {url} - {e}")
        return None


# ====================
# Step 6: Scrape All Pages
# ====================
def scrape_all_pages(clean_links):
    """Scrape all cleaned URLs and return a list of page data."""
    pages = []

    for url in tqdm(clean_links, desc="Scraping pages"):
        page = scrape_page(url)

        if page and len(page["content"]) > 100:
            pages.append(page)

    print(f"Total Pages Scraped: {len(pages)}")
    return pages


# ====================
# Main Execution
# ====================
if __name__ == "__main__":
    # Step 1: Verify connection
    print("=" * 50)
    print("Step 1: Verifying connection...")
    print("=" * 50)
    if not verify_connection(BASE_URL):
        print("Failed to connect to the target URL.")
        exit(1)

    # Step 2: Parse homepage
    print("\n" + "=" * 50)
    print("Step 2: Parsing homepage...")
    print("=" * 50)
    soup = get_page_soup(BASE_URL)
    print(f"Page Title: {soup.title.text}")

    # Step 3: Extract links
    print("\n" + "=" * 50)
    print("Step 3: Extracting internal links...")
    print("=" * 50)
    links = extract_links(soup, BASE_URL)
    for link in list(links)[:10]:
        print(f"  - {link}")

    # Step 4: Clean links
    print("\n" + "=" * 50)
    print("Step 4: Cleaning links...")
    print("=" * 50)
    cleaned = clean_links(links)
    for url in list(cleaned)[:20]:
        print(f"  - {url}")

    # Step 5: Test single page scrape
    print("\n" + "=" * 50)
    print("Step 5: Testing single page scrape...")
    print("=" * 50)
    test_page = scrape_page("https://sece.ac.in/department-aiml/")
    if test_page:
        print(f"Title: {test_page['title']}")
        print(f"Content preview: {test_page['content'][:500]}")

    # Step 6: Scrape all pages
    print("\n" + "=" * 50)
    print("Step 6: Scraping all pages...")
    print("=" * 50)
    pages = scrape_all_pages(cleaned)

    # Save results to JSON
    output_file = "scraped_data.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(pages, f, ensure_ascii=False, indent=2)
    print(f"\nResults saved to {output_file}")
