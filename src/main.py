import time
from scrapers.eroski_scraper import EroskiScraper
from scrapers.carrefour_scraper import CarrefourScraper

def main():
    start_time = time.time()
    print("\n🚀 Iniciando proceso de adquisición de datos...\n")

    scrapers = [
        ("Eroski", EroskiScraper(), "https://www.eroski.es/es/supermercado/categoria/lacteos", 2),
        ("Carrefour", CarrefourScraper(), "https://www.carrefour.es/supermercado/categoria/bebidas", 2)
    ]

    for name, scraper, category_url, max_pages in scrapers:
        print(f"🔹 Ejecutando scraper de {name}...")
        try:
            scraper.run_category(category_url, max_pages=max_pages)
            print(f"✅ {name}: scraping completado.\n")
        except Exception as e:
            print(f"❌ {name}: error durante la ejecución → {e}\n")

    elapsed = time.time() - start_time
    print(f"⏱️ Proceso finalizado en {elapsed/60:.2f} minutos.")

if __name__ == "__main__":
    main()
