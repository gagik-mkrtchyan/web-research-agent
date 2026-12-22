from urllib.request import Request, urlopen
from urllib.parse import urlparse
from config import DEFAULT_TIMEOUT, USER_AGENT


def download(url: str) -> str:

    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise ValueError("Invalid HTTP/HTTPS URL")

    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml"
    }

    request = Request(url, headers=headers)

    with urlopen(request, timeout=DEFAULT_TIMEOUT) as response:

        content_type = response.headers.get("Content-Type", "")

        if "html" not in content_type.lower():
            raise ValueError("URL did not return HTML")

        encoding = response.headers.get_content_charset() or "utf-8"

        return response.read(2_000_000).decode(
            encoding,
            errors="replace"
        )