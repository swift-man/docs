import unittest

from check_links import HubLinks, check_documents, check_links, readme_links


class LinkTests(unittest.TestCase):
    domain = "docs.example.com"
    tracked = {"Swift/documentation/swift/index.html", "Android/index.html"}

    def test_hub(self):
        parser = HubLinks()
        parser.feed('<header><a href="https://github.com/">GitHub</a></header>'
                    '<main>\n<a href="Swift/documentation/swift/">Swift</a>'
                    '\n<a href="/Android/index.html#packages">Android</a></main>')
        self.assertEqual(len(parser.links), 2)
        targets, errors = check_links("index.html", parser.links, self.tracked, self.domain)
        self.assertEqual(errors, [])
        self.assertEqual(set(targets), self.tracked)

    def test_readme(self):
        links = list(readme_links("## Documentation\n"
                                  "- [API](https://docs.example.com/Android/?lang=ko)\n"
                                  "## Notes\n[Other](other)"))
        self.assertEqual(len(links), 1)
        targets, errors = check_links("README.md", links, self.tracked, self.domain)
        self.assertEqual(errors, [])
        self.assertEqual(set(targets), {"Android/index.html"})

    def test_broken_links(self):
        for href in ["android/", "Missing/", "", "../Android/", "#top",
                     "https://other.example.com/Android/"]:
            with self.subTest(href=href):
                _, errors = check_links("index.html", [(7, href)], self.tracked, self.domain)
                self.assertIn("index.html:7:", errors[0])

    def test_empty_list(self):
        _, errors = check_links("README.md", [], self.tracked, self.domain)
        self.assertTrue(errors)

    def test_equivalent_entries_in_different_order(self):
        hub = [(3, "Swift/documentation/swift/"), (7, "/Android/index.html#packages")]
        readme = [(10, "https://docs.example.com/Android/?lang=ko"),
                  (11, "/Swift/documentation/swift/index.html")]
        self.assertEqual(check_documents(hub, readme, self.tracked, self.domain), [])

    def test_equal_counts_with_different_entries(self):
        hub = [(3, "Swift/documentation/swift/")]
        readme = [(10, "https://docs.example.com/Android/")]
        self.assertEqual(check_documents(hub, readme, self.tracked, self.domain), [
            "README.md: missing 'Swift/documentation/swift/index.html' (listed in index.html:3)",
            "index.html: missing 'Android/index.html' (listed in README.md:10)",
        ])
