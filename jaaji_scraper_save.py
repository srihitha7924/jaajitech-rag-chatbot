import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import pandas as pd
import time
from collections import deque

# ✅ Settings
base_url = "https://jaajitech.com"
visited = set()
data = []
MAX_PAGES = 100
queue = deque([base_url])

# ✅ Clean junk characters
def clean_text(text):
    return (
        str(text)
        .replace('\xa0', ' ')
        .replace('\u200b', ' ')
        .replace('\n', ' ')
        .replace('\r', ' ')
        .strip()
    )

# ✅ Crawl iteratively (no recursion)
def crawl_site():
    while queue and len(visited) < MAX_PAGES:
        url = queue.popleft()
        if url in visited:
            continue
        visited.add(url)

        try:
            print(f"🌐 Crawling: {url}")
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.text, "html.parser")

            # Extract h1/h2/h3 and their paragraph content
            for heading in soup.find_all(['h1', 'h2', 'h3']):
                title = clean_text(heading.get_text())
                paragraph = ""
                next_p = heading.find_next_sibling()
                while next_p and next_p.name != heading.name:
                    if next_p.name == "p":
                        paragraph += " " + clean_text(next_p.get_text())
                    next_p = next_p.find_next_sibling()

                if paragraph.strip():
                    data.append({
                        "URL": url,
                        "Title": title,
                        "Text": paragraph.strip()
                    })

            # Queue new internal links
            for link in soup.find_all("a", href=True):
                href = link["href"].strip()

                if (
                    not href or
                    href.startswith("#") or
                    href.startswith("mailto:") or
                    href.startswith("tel:") or
                    href.startswith("javascript:") or
                    "calendly.com" in href or
                    "<!--" in href or
                    "widget.js" in href or
                    "assets." in href
                ):
                    continue

                next_url = urljoin(url, href)
                if urlparse(next_url).netloc == urlparse(base_url).netloc:
                    queue.append(next_url)

            time.sleep(0.3)  # polite delay

        except requests.exceptions.Timeout:
            print(f"⏱️ Timeout: {url}")
        except Exception as e:
            print(f"⚠️ Failed: {url} → {e}")

# ✅ Main
if __name__ == "__main__":
    print("🔍 Starting crawl...")
    crawl_site()

    print(f"\n✅ Done: {len(visited)} pages visited")
    print(f"🧾 Total content blocks scraped: {len(data)}")

    if data:
        df = pd.DataFrame(data)
        df.drop_duplicates(subset=["URL", "Title", "Text"], inplace=True)
        df.to_csv("jaaji_data.csv", index=False, encoding="utf-8")
        print("📁 Saved to jaaji_data.csv")
    else:
        print("⚠️ No data scraped.")
