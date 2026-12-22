from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse, urldefrag

from scraper.downloader import download
from config import MAX_LINKS, MAX_PAGE_CHARS

SYSTEM_PROMPT = """
You are an autonomous web research agent.

Your task is to extract contact information from websites.

Instructions:

1. Start with the provided website.
2. Examine the available page content and links.
3. If contact information is missing, look for:
   - Contact
   - About Us
   - Locations
   - Our Team
   - Footer information
4. Use fetch_page to open relevant pages.
5. Do not invent information.
6. Only report information explicitly found on the website.
7. Include the source URL for every result.
8. Stop when sufficient information is found.

Return results in this format:

Phone:
Email:
Address:
Source URL:
Confidence:
"""

class PageParser(HTMLParser):

    def __init__(self):
        super().__init__()

        self.text = []
        self.links = []
        self.skip_depth = 0

    def handle_starttag(self, tag, attrs):

        if tag in ("script", "style", "noscript"):
            self.skip_depth += 1

        if tag == "a":
            href = dict(attrs).get("href")

            if href:
                self.links.append(href)

    def handle_endtag(self, tag):

        if tag in ("script", "style", "noscript"):
            self.skip_depth = max(0, self.skip_depth - 1)

    def handle_data(self, data):

        if not self.skip_depth and data.strip():
            self.text.append(data.strip())


def fetch_page(url: str) -> str:

    try:

        html = download(url)

        parser = PageParser()
        parser.feed(html)

        base_domain = urlparse(url).hostname

        links = []
        seen = set()

        for link in parser.links:

            full_url = urldefrag(urljoin(url, link))[0]
            parsed = urlparse(full_url)

            if (
                parsed.scheme in ("http", "https")
                and parsed.hostname == base_domain
                and full_url not in seen
            ):
                links.append(full_url)
                seen.add(full_url)

            if len(links) >= MAX_LINKS:
                break

        text = " ".join(parser.text)
        text = text[:MAX_PAGE_CHARS]

        return (
            f"PAGE URL: {url}\n\n"
            f"LINKS:\n" + "\n".join(links) +
            f"\n\nPAGE CONTENT:\n{text}"
        )

    except Exception as e:

        return f"Error fetching page: {str(e)}"