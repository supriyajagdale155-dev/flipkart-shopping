from scraper import FlipkartScraper

scraper = FlipkartScraper()

phones = scraper.run()

print("\n===== SHORTLISTED PHONES =====\n")

for phone in phones:
    print(phone["name"])
    print(phone["url"])
    print("-" * 50)