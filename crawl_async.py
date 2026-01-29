import asyncio
import aiohttp
from urllib.parse import urlparse
from crawl import normalize_url, extract_page_data

async def get_html(url, session):
    header = {"User-Agent": "BootCrawler/1.0"}
    try:
        async with session.get(url, headers=header, timeout=10) as response:
            if response.status >= 400:
                print(f"Error {response.status} accessing {url}")
                return None
            
            content_type = response.headers.get("content-type", "")
            if "text/html" not in content_type:
                print(f"Non-HTML content type at {url}: {content_type}")
                return None
                
            return await response.text()
    except Exception as e:
        print(f"Network error accessing {url}: {e}")
        return None

async def crawl_page(base_url, current_url=None, page_data=None, session=None):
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
    
    # Needs a session!
    if session is None:
        print("Error: No session provided for async crawl")
        return page_data

    html = await get_html(current_url, session)
    if not html:
        return page_data
        
    data = extract_page_data(html, current_url)
    page_data[normalized_current] = data
    
    # Gather all tasks concurrently!
    tasks = []
    for next_link in data["outgoing_links"]:
        tasks.append(crawl_page(base_url, next_link, page_data, session))
    
    await asyncio.gather(*tasks)
        
    return page_data
