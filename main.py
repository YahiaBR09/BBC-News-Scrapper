import re
import requests
from bs4 import BeautifulSoup
import pandas as pd

# ----------------------------
# Configuration
# ----------------------------
url = "https://www.bbc.com/news"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

# ----------------------------
# Request page
# ----------------------------
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

data = []
seen_links = set()

# ----------------------------
# Convert time text into minutes
# (used for sorting articles)
# ----------------------------
def convert_time_to_minutes(time_text):
    if not time_text or time_text == "N/A":
        return 999999
    time_text = time_text.lower()
    numbers = re.findall(r'\d+', time_text)
    if not numbers:
        return 999999
    value = int(numbers[0])
    if 'min' in time_text:
        return value
    elif 'hr' in time_text or 'hour' in time_text:
        return value * 60
    elif 'day' in time_text:
        return value * 1440
    return 999999

# Try to get main content area first
main_content = soup.find("main") or soup.find("article", class_="sc-f70ac28-0 hPzhde")

if main_content:
    #2. Absolute flexibility: We search for all links directly within the main content.
    all_links = main_content.find_all("a")

    for link_tag in all_links:
        link = link_tag.get("href")
        if not link or "/videos/" in link or "cloud.email" in link:
            continue
            
        if link.startswith("/"):
            link = "https://www.bbc.com" + link

        # Prevent duplication (If the link has already been retrieved with all its data, we will skip it)
        if link in seen_links:
            continue

        # 3. Extract data from within the link itself (since the link always contains the title and meta data)
        headline_tag = link_tag.find(attrs={"data-testid": "card-headline"})
        time_tag = link_tag.find(attrs={"data-testid": "card-metadata-lastupdated"})
        location_tag = link_tag.find(attrs={"data-testid": "card-metadata-tag"})

        # Strict flexibility condition: We will only take the link if we find a title and a time description within it
        if headline_tag and time_tag:
            title = headline_tag.get_text(strip=True)
            time_text = time_tag.get_text(strip=True)
            location = location_tag.get_text(strip=True) if location_tag else "Global"

            if len(title) < 15:
                continue

            seen_links.add(link)
            minutes_ago = convert_time_to_minutes(time_text)

            data.append({
                "title": title,
                "link": link,
                "location": location,
                "time_posted": time_text,
                "sort_minutes": minutes_ago
            })

# ----------------------------
# Save dataset
# ----------------------------
if data:
    df = pd.DataFrame(data)
    
    # Order from newest to oldest
    df = df.sort_values(by="sort_minutes", ascending=True)
    df = df.drop(columns=["sort_minutes"])
    
    df.to_csv("news.csv", index=False, encoding="utf-8-sig")
    print(f"Successfully! The flexible script collected {len(df)} articles from various card types 🚀")
else:
    print("No live articles found.")