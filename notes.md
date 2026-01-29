# Web Crawlers & AI Bots: Simplified Notes

## 1. What is a Web Crawler?
*   **Also known as:** Spider, Search Engine Bot.
*   **Definition:** Software that automatically browses (crawls) the internet to download and index content.
*   **Goal:** To organize the internet's information so it can be found via search engines like Google.
*   **Why "Spider"?** Because they traverse the "World Wide Web."

## 2. What is an AI Web Crawler?
A specialized type of crawler used for Artificial Intelligence.
*   **Purpose:**
    *   **Training LLMs:** Collecting massive amounts of text to train models (like ChatGPT).
    *   **Live Retrieval:** Fetching up-to-date information for AI assistants to answer user questions.
    *   **Indexing:** Mapping content for AI to reference.

## 3. How Crawlers Work vs. How Indexing Works
*   **Crawling (The Discovery):**
    1.  **Seeds:** Starts with a list of known URLs.
    2.  **Link Following:** Visits those pages and finds links to other pages.
    3.  **Repeat:** Follows those new links infinitely to discover the web.
*   **Indexing (The Organization):**
    *   Like building a **library catalog**.
    *   It analyzes text and **metadata** (titles, descriptions) to understand what a page is about.
    *   Stores this info so search engines can quickly match it to user queries.

## 4. Crawling Policies (How bots decide what to visit)
Crawlers cannot visit every page instantly. They prioritize based on:
*   **Importance:** Pages with high traffic or many other sites linking to them.
*   **Freshness:** Re-visiting pages often to check for updates.
*   **Robots.txt:** A "rulebook" file on a website that tells bots which pages they are **allowed** or **disallowed** from visiting.

## 5. Web Crawling vs. Web Scraping
| Feature | Web Crawling | Web Scraping |
| :--- | :--- | :--- |
| **Primary Goal** | Indexing content for search/discovery. | Extracting specific data for use/analysis. |
| **Scope** | Broad & Continuous (follows links everywhere). | Targeted (focused on specific sites/data). |
| **Behavior** | Generally polite; respects `robots.txt`. | Can be aggressive; often ignores rules. |
| **Example** | Google listing your site in search results. | A competitor downloading your price list. |

## 6. Impact on SEO (Search Engine Optimization)
*   **Visibility:** You **need** crawlers to visit your site to appear in Google search results.
*   **Traffic Shift:** AI crawlers might answer user questions directly in a chat, meaning fewer users might actually click through to your website.

## 7. Controlling Bot Access
Website owners can control bots to save money (bandwidth) or protect content (copyright).
*   **Robots.txt:** The standard way to say "No Entry" to specific bots or pages.
*   **Noindex Tag:** A code snippet that says "You can read this, but don't show it in search results."
*   **Bot Management:** Tools (like Cloudflare) that block "bad" bots (scrapers) but let "good" bots (Google) through.

## 8. Common Bots List
### Search Engine Bots (The "Good" Spiders)
*   **Google:** `Googlebot`
*   **Bing:** `Bingbot`
*   **DuckDuckGo:** `DuckDuckBot`
*   **Baidu:** `Baiduspider`
*   **Yandex:** `YandexBot`

### AI Bots (The New Generation)
*   **OpenAI:** `GPTBot`, `ChatGPT-User`
*   **Anthropic:** `Claudebot`
*   **Google:** `GoogleOther`
*   **Meta:** `Meta-ExternalAgent`
*   **ByteDance:** `Bytespider`