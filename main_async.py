import sys
import asyncio
import aiohttp
from crawl_async import crawl_page

async def main():
    if len(sys.argv) < 2:
        print("no website provided")
        sys.exit(1)
    
    if len(sys.argv) > 2:
        print("too many arguments provided")
        sys.exit(1)
        
    base_url = sys.argv[1]
    
    print(f"starting async recursive crawl of: {base_url}")
    
    # Context Manager for the Async Session
    async with aiohttp.ClientSession() as session:
        data = await crawl_page(base_url, session=session)

        print(f"\nCrawl complete! Found {len(data)} pages.")
        for url, info in data.items():
            print(f"\nURL: {info['url']}")
            print(f"Title: {info['h1']}")
            print(f"Links: {len(info['outgoing_links'])}")

if __name__ == "__main__":
    asyncio.run(main())
