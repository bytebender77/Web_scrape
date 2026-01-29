from crawl import crawl_page
import sys  # 1. Grab the "System" toolbox

def main():
    # sys.argv is a LIST of words you typed in the terminal.
    # checking [main.py, https://google.com]
    
    # 2. Check if the list is too short (less than 2 words)
    #    This means you only typed "main.py" and forgot the URL.
    if len(sys.argv) < 2:
        print("no website provided")
        sys.exit(1)  # 3. Crash/Exit the program with an error code (1 means error)
    
    # 4. Check if the list is too long (more than 2 words)
    if len(sys.argv) > 2:
        print("too many arguments provided")
        sys.exit(1)
        
    # 5. If we get here, we have exactly 2 words. 
    #    The URL is the second word (index 1).
    base_url = sys.argv[1]
    
    # 6. Success! Print the message.
    print(f"starting recursive crawl of: {base_url}")
    
    data = crawl_page(base_url)

    print(f"\nCrawl complete! Found {len(data)} pages.")
    for url, info in data.items():
        print(f"\nURL: {info['url']}")
        print(f"Title: {info['h1']}")
        print(f"Links: {len(info['outgoing_links'])}")

# 7. This is standard Python boilerplate.
#    It basically says: "If I am run directly, start the main function."
if __name__ == "__main__":
    main()