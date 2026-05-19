from bs4 import BeautifulSoup
import requests

def fetch_news_from_smolai():
    """
    Fetch and save recent issue content from Smol.ai news.

    This function scrapes the Smol.ai "issues" page (https://news.smol.ai/issues)
    and downloads the full content for up to the first five issue entries found
    on that page.
    
    Files are created in a directory named with the current date in
    YYYYMMDD format (created if necessary). Each file is named using the
    issue slug (last path segment of the issue URL) and an index suffix to
    avoid collisions, for example: "20260519/news_some-issue-123_0.txt".

    Returns:
    - True on successful completion of the scraping loop (even if some
        individual issue pages failed).
    - On a requests.exceptions.RequestException when fetching the main
        issues page, prints an error and returns (None, None).
    """
    
    try:
        smolai_news_url = f'https://news.smol.ai/issues'
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36",
            "Accept-Language": "en-US,en;q=0.9",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Referer": "https://www.google.com/",
        }
        data = requests.get(smolai_news_url, headers=headers, timeout=10)
        data.raise_for_status()
        soup = BeautifulSoup(data.text, "html.parser")
        news_boxes = soup.find_all(class_='group relative arrow-card')
        for idx, newsbox in enumerate(news_boxes[:5]):
            try:
                news_url = newsbox.find('a')['href']
                
                data = requests.get(f"https://news.smol.ai{news_url}", headers=headers, timeout=10)
                data.raise_for_status()
                soup = BeautifulSoup(data.text, "html.parser")
                content = soup.find(class_="content-area").text

                full_content = content.split('AI Twitter Recap')[-1].split('AI Discords')[0].strip()
                import os
                from datetime import datetime as dt
                today = dt.now().strftime('%Y%m%d')
                os.makedirs(today, exist_ok=True)
                with open(f"{today}/news_{news_url.split('/')[-1]}_{idx}.txt", "w", encoding="utf-8") as f:
                    f.write(full_content)
                print(f"News content saved to {today}/news_{news_url.split('/')[-1]}_{idx}.txt")
            except Exception as e:
                continue
        return True
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
        return None, None