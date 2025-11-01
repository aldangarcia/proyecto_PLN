from scrapers.base_scraper import BaseScraper
import os

class EroskiScraper(BaseScraper):
    def __init__(self, base_url="https://www.eroski.es", raw_folder="raw/eroski/"):
        super().__init__(base_url)
        self.raw_folder = raw_folder
        os.makedirs(self.raw_folder, exist_ok=True)

    def crawl_category(self, category_url, max_pages=10):
        product_links = []
        for page in range(1, max_pages+1):
            url = f"{category_url}?page={page}"
            try:
                soup = self.get_soup(url)
            except Exception as e:
                print(e)
                break
            links = [self.base_url + a.get('href') for a in soup.select("a.product-link")]
            if not links:
                break
            product_links.extend(links)
            self.wait(min_delay=1, max_delay=3)  # espera aleatoria
        return product_links

    def scrape_product(self, product_url):
        soup = self.get_soup(product_url)
        return self.parse_product(soup, product_url)

    def parse_product(self, soup, url):
        product_data = {'url': url}
        product_data['name'] = soup.select_one("h1.product-title").text.strip() if soup.select_one("h1.product-title") else None
        product_data['price'] = soup.select_one("span.price").text.strip() if soup.select_one("span.price") else None
        nutrition = {}
        for row in soup.select("table.nutrition tr"):
            cols = row.find_all("td")
            if len(cols) == 2:
                nutrition[cols[0].text.strip()] = cols[1].text.strip()
        product_data['nutritional_info'] = nutrition
        return product_data

    def run_category(self, category_url, max_pages=10):
        links = self.crawl_category(category_url, max_pages)
        print(f"[INFO] Encontrados {len(links)} productos.")
        for url in links:
            try:
                data = self.scrape_product(url)
                safe_name = data.get('name', 'product').replace("/", "_").replace(" ", "_")
                self.save_json(data, self.raw_folder, f"{safe_name}.json")
                self.wait(min_delay=1, max_delay=3)
            except Exception as e:
                print(f"[ERROR] Fallo en {url}: {e}")
                self.wait(min_delay=5, max_delay=10)  # espera mayor en caso de error
