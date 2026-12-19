import unittest

from check_links import HubLinks, check_links, readme_links


class LinkTests(unittest.TestCase):
    domain = "docs.example.com"
    tracked = {"Swift/documentation/swift/index.html", "Android/index.html"}

    def test_hub(self):
        parser = HubLinks()
        parser.feed('<header><a href="https://github.com/">GitHub</a></header>'
                    '<main>\n<a href="Swift/documentation/swift/">Swift</a>'
                    '\n<a href="/Android/index.html#packages">Android</a></main>')
        self.assertEqual(len(parser.links), 2)
        self.assertEqual(check_links("index.html", parser.links, self.tracked, self.domain), [])

    def test_readme(self):
        links = list(readme_links("## Documentation\n"
                                  "- [API](https://docs.example.com/Android/?lang=ko)\n"
                                  "## Notes\n[Other](other)"))
        self.assertEqual(len(links), 1)
        self.assertEqual(check_links("README.md", links, self.tracked, self.domain), [])

    def test_broken_links(self):
        for href in ["android/", "Missing/", "", "../Android/", "#top",
                     "https://other.example.com/Android/"]:
            with self.subTest(href=href):
                errors = check_links("index.html", [(7, href)], self.tracked, self.domain)
                self.assertIn("index.html:7:", errors[0])

    def test_empty_list(self):
        self.assertTrue(check_links("README.md", [], self.tracked, self.domain))
