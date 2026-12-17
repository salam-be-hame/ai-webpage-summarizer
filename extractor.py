from trafilatura import fetch_url, extract, extract_metadata
from playwright.sync_api import sync_playwright, Error


class WebContentExtractor:
    def __init__(self, min_words: int=50):
         self.min_words = min_words


    def static_extract_content_(self, url:str) -> str|None:
        downloaded = fetch_url(url)
        if not downloaded:
                return None

        content = extract(downloaded, include_comments=False)
        if not content:
            return None
        
        meta = extract_metadata(downloaded)
        title = meta.title if meta else None
        if title:
            return title + "\n\n" + content
        return content


    def dynamic_extract_content_(self, url: str) -> str|None:
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=False)

                try:
                    page = browser.new_page()
                    response = page.goto(url, wait_until="load", timeout=30000)

                    if response is None or not response.ok:
                        return None

                    page.wait_for_timeout(2000)

                    title = page.title()
                    html = page.content()

                finally:
                    browser.close()

        except Error as exc:
            print(f"Playwright error: {exc}")
            return None

        content = extract(html, include_comments=False)

        if not content:
            return None

        if title:
            return title + "\n\n" + content

        return content


    # Fallback Strategy
    def is_valid_content_(self, content: str|None) -> bool:
        if content is None:
            return False
        elif len(content.split()) <= self.min_words:
            return False
        return True


    def get_content(self, url: str)-> str | None:
        static_content = self.static_extract_content_(url)
        if not self.is_valid_content_(static_content):
            dynamic_content = self.dynamic_extract_content_(url)
            if not self.is_valid_content_(dynamic_content):
                return None
            return dynamic_content
        return static_content



