from playwright.sync_api import sync_playwright
import re


class FlipkartScraper:

    def __init__(self):
        self.browser = None
        self.page = None

    def start(self):
        playwright = sync_playwright().start()

        self.browser = playwright.chromium.launch(
            headless=False
        )

        self.page = self.browser.new_page()

        self.page.goto("https://www.flipkart.com")

        self.page.wait_for_timeout(4000)

    def close_popup(self):
        try:
            self.page.locator("button:has-text('✕')").click()
        except:
            pass

    def search_product(self, product):

        search_box = self.page.locator("input[name='q']")

        search_box.fill(product)

        search_box.press("Enter")

        self.page.wait_for_load_state("networkidle")

    def scroll_page(self):

        last_height = 0

        while True:

            self.page.mouse.wheel(0, 5000)

            self.page.wait_for_timeout(2000)

            new_height = self.page.evaluate(
                "document.body.scrollHeight"
            )

            if new_height == last_height:
                break

            last_height = new_height

    def get_product_links(self):

        links = []

        cards = self.page.locator("a[href*='/p/']")

        count = cards.count()

        print(f"Products Found : {count}")

        for i in range(count):

            try:

                href = cards.nth(i).get_attribute("href")

                if href:

                    if href.startswith("/"):

                        href = "https://www.flipkart.com" + href

                    if href not in links:

                        links.append(href)

            except:
                pass

        return links

    def read_warranty(self, url):

        page = self.browser.new_page()

        try:

            page.goto(url)

            page.wait_for_timeout(3000)

            text = page.locator("body").inner_text()

            page.close()

            return text

        except:

            page.close()

            return ""

    def warranty_more_than_one_year(self, text):

        text = text.lower()

        patterns = [

            r'2\s*year',
            r'3\s*year',
            r'4\s*year',
            r'5\s*year',
            r'18\s*month',
            r'24\s*month',
            r'36\s*month',
            r'48\s*month'

        ]

        for p in patterns:

            if re.search(p, text):
                return True

        return False

    def extract_name(self, text):

        lines = text.split("\n")

        if len(lines) > 0:

            return lines[0]

        return "Unknown"

    def filter_products(self, links):

        shortlisted = []

        total = len(links)

        for i, link in enumerate(links):

            print(f"Checking {i+1}/{total}")

            text = self.read_warranty(link)

            if self.warranty_more_than_one_year(text):

                name = self.extract_name(text)

                shortlisted.append({

                    "name": name,

                    "url": link

                })

                print("Added :", name)

        return shortlisted

    def run(self):

        self.start()

        self.close_popup()

        self.search_product("oppo mobile")

        self.scroll_page()

        links = self.get_product_links()

        result = self.filter_products(links)

        self.browser.close()

        return result