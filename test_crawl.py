import unittest
from crawl import normalize_url, get_h1_from_html, get_first_paragraph_from_html, get_urls_from_html, get_images_from_html, extract_page_data


class TestNormalizeUrl(unittest.TestCase):
    def test_normalize_url_https_with_trailing_slash(self):
        input_url = "https://blog.boot.dev/path/"
        actual = normalize_url(input_url)
        expected = "blog.boot.dev/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_https_without_trailing_slash(self):
        input_url = "https://blog.boot.dev/path"
        actual = normalize_url(input_url)
        expected = "blog.boot.dev/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_http_with_trailing_slash(self):
        input_url = "http://blog.boot.dev/path/"
        actual = normalize_url(input_url)
        expected = "blog.boot.dev/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_http_without_trailing_slash(self):
        input_url = "http://blog.boot.dev/path"
        actual = normalize_url(input_url)
        expected = "blog.boot.dev/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_deep_path(self):
        input_url = "https://example.com/a/b/c/d/"
        actual = normalize_url(input_url)
        expected = "example.com/a/b/c/d"
        self.assertEqual(actual, expected)

    def test_normalize_url_root_path(self):
        input_url = "https://example.com/"
        actual = normalize_url(input_url)
        expected = "example.com"
        self.assertEqual(actual, expected)

    def test_normalize_url_no_path(self):
        input_url = "https://example.com"
        actual = normalize_url(input_url)
        expected = "example.com"
        self.assertEqual(actual, expected)

    def test_normalize_url_mixed_case_host(self):
        input_url = "https://Blog.Boot.Dev/Path"
        actual = normalize_url(input_url)
        expected = "blog.boot.dev/Path"
        self.assertEqual(actual, expected)


class TestGetH1FromHtml(unittest.TestCase):
    def test_get_h1_from_html_basic(self):
        input_body = '<html><body><h1>Test Title</h1></body></html>'
        actual = get_h1_from_html(input_body)
        expected = "Test Title"
        self.assertEqual(actual, expected)

    def test_get_h1_from_html_no_h1(self):
        input_body = '<html><body><h2>Not an H1</h2></body></html>'
        actual = get_h1_from_html(input_body)
        expected = ""
        self.assertEqual(actual, expected)

    def test_get_h1_from_html_nested(self):
        input_body = '<html><body><div><h1>Nested Title</h1></div></body></html>'
        actual = get_h1_from_html(input_body)
        expected = "Nested Title"
        self.assertEqual(actual, expected)

    def test_get_h1_from_html_with_whitespace(self):
        input_body = '<html><body><h1>  Spaced Title  </h1></body></html>'
        actual = get_h1_from_html(input_body)
        expected = "  Spaced Title  "
        self.assertEqual(actual, expected)


class TestGetFirstParagraphFromHtml(unittest.TestCase):
    def test_get_first_paragraph_from_html_main_priority(self):
        input_body = '''<html><body>
            <p>Outside paragraph.</p>
            <main>
                <p>Main paragraph.</p>
            </main>
        </body></html>'''
        actual = get_first_paragraph_from_html(input_body)
        expected = "Main paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_no_main(self):
        input_body = '''<html><body>
            <p>First paragraph.</p>
            <p>Second paragraph.</p>
        </body></html>'''
        actual = get_first_paragraph_from_html(input_body)
        expected = "First paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_no_p(self):
        input_body = '<html><body><div>No paragraph here.</div></body></html>'
        actual = get_first_paragraph_from_html(input_body)
        expected = ""
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_empty_main(self):
        input_body = '''<html><body>
            <main></main>
            <p>Fallback paragraph.</p>
        </body></html>'''
        actual = get_first_paragraph_from_html(input_body)
        expected = "Fallback paragraph."
        self.assertEqual(actual, expected)



class TestGetUrlsFromHtml(unittest.TestCase):
    def test_get_urls_from_html_absolute(self):
        html = '<html><body><a href="https://blog.boot.dev"><span>Boot.dev</span></a></body></html>'
        base_url = "https://blog.boot.dev"
        expected = ["https://blog.boot.dev"]
        self.assertEqual(get_urls_from_html(html, base_url), expected)

    def test_get_urls_from_html_relative(self):
        html = '<html><body><a href="/path/one"><span>Boot.dev</span></a></body></html>'
        base_url = "https://blog.boot.dev"
        expected = ["https://blog.boot.dev/path/one"]
        self.assertEqual(get_urls_from_html(html, base_url), expected)

    def test_get_urls_from_html_multiple(self):
        html = '<html><body><a href="/path/one">1</a><a href="https://other.com">2</a></body></html>'
        base_url = "https://blog.boot.dev"
        expected = ["https://blog.boot.dev/path/one", "https://other.com"]
        self.assertEqual(get_urls_from_html(html, base_url), expected)


class TestGetImagesFromHtml(unittest.TestCase):
    def test_get_images_from_html_relative(self):
        html = '<html><body><img src="/images/logo.png" /></body></html>'
        base_url = "https://blog.boot.dev"
        expected = ["https://blog.boot.dev/images/logo.png"]
        self.assertEqual(get_images_from_html(html, base_url), expected)
    
    def test_get_images_from_html_absolute(self):
        html = '<html><body><img src="https://other.com/logo.png" /></body></html>'
        base_url = "https://blog.boot.dev"
        expected = ["https://other.com/logo.png"]
        self.assertEqual(get_images_from_html(html, base_url), expected)
        
    def test_get_images_from_html_missing(self):
        html = '<html><body><img alt="no src" /></body></html>'
        base_url = "https://blog.boot.dev"
        self.assertEqual(get_images_from_html(html, base_url), [])


class TestExtractPageData(unittest.TestCase):
    def test_extract_page_data_basic(self):
        input_url = "https://blog.boot.dev"
        input_body = '''<html><body>
            <h1>Test Title</h1>
            <p>This is the first paragraph.</p>
            <a href="/link1">Link 1</a>
            <img src="/image1.jpg" alt="Image 1">
        </body></html>'''
        
        actual = extract_page_data(input_body, input_url)
        
        expected = {
            "url": "https://blog.boot.dev",
            "h1": "Test Title",
            "first_paragraph": "This is the first paragraph.",
            "outgoing_links": ["https://blog.boot.dev/link1"],
            "image_urls": ["https://blog.boot.dev/image1.jpg"]
        }
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
