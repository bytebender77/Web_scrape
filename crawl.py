from urllib.parse import urlparse,urljoin
import requests
from bs4 import BeautifulSoup

def get_html(url):
    header = {
        "User-Agent": "BootCrawler/1.0"
    }

    try:
        response = requests.get(url, headers=header, timeout=10)
    except Exception as e:
        raise Exception(f"Network error accessing {url}: {e}")

    if response.status_code >= 400:
        raise Exception(f"Error 400+ accessing {url}")
    
    content_type = response.headers.get("content-type", "")
    if "text/html" not in content_type:
        raise Exception(f"Non-HTML content type at {url}: {content_type}")
        
    return response.text


def normalize_url(url: str) -> str:
    """
    Normalizes a URL by removing the scheme (http/https) and trailing slashes.
    This allows comparison of URLs that point to the same page.

    Examples:
        "https://blog.boot.dev/path/" -> "blog.boot.dev/path"
        "http://blog.boot.dev/path"   -> "blog.boot.dev/path"
    """
    parsed = urlparse(url)
    # Get the host (netloc) and path
    host = parsed.netloc.lower()
    path = parsed.path

    # Remove trailing slash from path
    if path.endswith("/"):
        path = path[:-1]

    # Combine host and path
    normalized = f"{host}{path}"
    return normalized

def get_h1_from_html(html):

    soup = BeautifulSoup(html, 'html.parser')
    h1_tag = soup.find('h1')
    if h1_tag:
        return h1_tag.get_text()
    return ""

def get_first_paragraph_from_html(html):

    soup  = BeautifulSoup(html, 'html.parser')

    main_tag = soup.find('main')
    if main_tag:
        p_tag = main_tag.find("p")
        if p_tag:
            return p_tag.get_text()
        
    p_tag = soup.find('p')
    if p_tag:
        return p_tag.get_text()
    return ""


def get_urls_from_html(html, base_url):
    soup = BeautifulSoup(html, 'html.parser')
    urls = []
    for anchor in soup.find_all("a"):
        href = anchor.get("href")
        if href:
            absolute_url = urljoin(base_url, href)
            urls.append(absolute_url)
    return urls


def get_images_from_html(html, base_url):
    soup = BeautifulSoup(html, 'html.parser')
    urls = []
    for img in soup.find_all("img"):
        src = img.get("src")
        if src:
            absolute_url = urljoin(base_url, src)
            urls.append(absolute_url)
    return urls


def extract_page_data(html, page_url):
    data = {
        "url": page_url,
        "h1": get_h1_from_html(html),
        "first_paragraph": get_first_paragraph_from_html(html),
        "outgoing_links": get_urls_from_html(html, page_url),
        "image_urls": get_images_from_html(html, page_url)
    }
    return data


def crawl_page(base_url, current_url=None, page_data=None):
    if current_url is None:
        current_url = base_url
    if page_data is None:
        page_data = {}
        
    # Check domain
    if urlparse(base_url).netloc != urlparse(current_url).netloc:
        return page_data

    # Check visited
    normalized_current = normalize_url(current_url)
    if normalized_current in page_data:
        return page_data

    print(f"Crawling: {current_url}")

    try:
        html = get_html(current_url)
        data = extract_page_data(html, current_url)
        page_data[normalized_current] = data
        
        for next_link in data["outgoing_links"]:
            crawl_page(base_url, next_link, page_data)
            
    except Exception as e:
        print(f"Error crawling {current_url}: {e}")
        
    return page_data