from scrapers.base_scraper import BaseScraper
import os

class CarrefourScraper(BaseScraper):
    def __init__(self, base_url="https://www.carrefour.es", raw_folder="raw/carrefour/"):
        super().__init__(base_url)
        self.raw_folder = raw_folder
        os.makedirs(self.raw_folder, exist_ok=True)

    # ---------------------- CRAWLER ----------------------
    def crawl_category(self, category_url, max_pages=10):
        """Recoge todos los enlaces de productos de una categoría."""
        product_links = []
        for page in range(1, max_pages + 1):
            url = f"{category_url}?page={page}"
            try:
                soup = self.get_soup(url)
            except Exception as e:
                print(f"[ERROR] No se pudo acceder a la página {page}: {e}")
                break

            # TODO: Ajustar el selector de producto según la web real de Carrefour
            links = [self.base_url + a.get("href") for a in soup.select("a.product-card-title-link")]
            if not links:
                break
            product_links.extend(links)
            print(f"[INFO] Página {page}: {len(links)} productos encontrados")
            self.wait(min_delay=1, max_delay=3)
        return product_links

    # ---------------------- SCRAPER ----------------------
    def scrape_product(self, product_url):
        """Descarga y parsea un producto individual."""
        soup = self.get_soup(product_url)
        return self.parse_product(soup, product_url)

    # ---------------------- PARSER ----------------------
    def parse_product(self, soup, url):
        """Extrae los datos estructurados del producto."""
        product_data = {'url': url}

        # TODO: Ajustar selectores según el HTML de Carrefour
        product_data['name'] = soup.select_one("h1.product-name").text.strip() if soup.select_one("h1.product-name") else None
        product_data['price'] = soup.select_one("span[itemprop='price']").text.strip() if soup.select_one("span[itemprop='price']") else None

        # Nutrientes
        nutrition = {}
        for row in soup.select("table.nutrition tr"):
            cols = row.find_all("td")
            if len(cols) == 2:
                nutrition[cols[0].text.strip()] = cols[1].text.strip()
        product_data['nutritional_info'] = nutrition

        return product_data

    # ---------------------- RUN ----------------------
    def run_category(self, category_url, max_pages=10):
        """Ejecuta el flujo completo: crawl → scrape → parse → save."""
        links = self.crawl_category(category_url, max_pages)
        print(f"[INFO] Se encontraron {len(links)} productos totales.")

        for url in links:
            try:
                data = self.scrape_product(url)
                safe_name = data.get("name", "product").replace("/", "_").replace(" ", "_")
                self.save_json(data, self.raw_folder, f"{safe_name}.json")
                print(f"[OK] Guardado: {safe_name}")
                self.wait(min_delay=1, max_delay=3)
            except Exception as e:
                print(f"[ERROR] Fallo en {url}: {e}")
                self.wait(min_delay=5, max_delay=10)
