from newspaper import Article
import requests


def scrape_url(url: str) -> str:
    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/125.0.0.0 Safari/537.36"
            )
        }

        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        article = Article(url)
        article.set_html(response.text)
        article.parse()

        text = f"{article.title} {article.text}"
        return text.strip()

    except Exception as e:
        print(f"Scraping failed for {url}: {e}")
        return ""