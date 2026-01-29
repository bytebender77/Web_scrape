# Web Crawler Architecture & Flow

Here is the textual representation of the Web Crawler process.

https://google.com
https://wikipedia.org
https://example.com


❌ 404 → page ignore

❌ 403 → access denied

❌ 500 → server issue

✅ 200 → page mil gaya


Robots.txt

User-agent: *
Disallow: /admin/
Allow: /


<html>
  <head>
    <title>Learn Web Crawlers</title>
    <meta name="description" content="Web crawler explained">
  </head>
  <body>
    <h1>What is a Web Crawler?</h1>
    <p>A web crawler is a bot...</p>
    <a href="/seo-guide">SEO Guide</a>
  </body>
</html>




<meta name="description" content="Learn how web crawlers work">
<meta name="robots" content="noindex">




<a href="">



<a href="/blog">Follow</a>
<a href="login.html">Skip</a>



score



index:  


Keywords

Page URL

Topic

Last updated time

Link relationships



Google crawler.    AI crawler.(knowledge absorb) ????

content copy : Text ka tokenized form



➡️ Training
➡️ Fine-tuning
➡️ Evaluation






Crawler ka kaam:
➡️ Permission check
➡️ Page fetch
➡️ Content samajhna
➡️ Links follow karna
➡️ Data store karna
➡️ Repeat forever






## 1. Initialization
1.  **Seed URLs** (Start List)
    *   *The process begins with a list of known, reliable websites.*
    *   ⬇
2.  **URL Queue** (The Frontier)
    *   *A waiting line for all the pages that need to be visited.*

## 2. The Crawling Loop
1.  **Fetcher / Bot** (The Worker)
    *   *Takes one URL from the Queue.*
    *   ⬇
2.  **Permission Check** (`robots.txt`)
    *   *Asks the website: "Am I allowed to enter?"*
    *   ❌ **If NO:** Stop processing this page.
    *   ✅ **If YES:** Download the HTML content.

## 3. Data Processing (The Fork)
Once content is downloaded, it goes down one of two paths based on the bot type:

### Path A: Search Engines (e.g., Google, Bing)
1.  **Indexer**
    *   *Organizes content by keywords, topics, and metadata.*
    *   ⬇
2.  **Search Database**
    *   *The massive library where the index is stored.*
    *   ⬇
3.  **Ranking Algorithm**
    *   *When a User searches, this picks the best result from the Database.*

### Path B: AI Models (e.g., ChatGPT, Gemini)
1.  **Data Cleaning**
    *   *Strips out code, ads, and noise to get pure text.*
    *   ⬇
2.  **Usage**
    *   **Option 1: LLM Training** (Teaching the model new knowledge).
    *   **Option 2: Live Retrieval** (Fetching current facts for an immediate answer).

## 4. Discovery (The Cycle)
After processing the content, the bot prepares for the next round:

1.  **Link Extractor**
    *   *Finds all hyperlinks on the current page.*
    *   ⬇
2.  **Prioritization**
    *   *Decides: Is this a new link? Is it important?*
    *   ⬇
3.  **Back to Queue**
    *   *Adds the interesting new links to the URL Queue.*
    *   🔄 **The process repeats.**



uv init your-project-name
cd your-project-name
uv venv
