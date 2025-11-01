import requests
from bs4 import BeautifulSoup
import time
import random
import os
import json

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
    "Mozilla/5.0 (X11; Linux x86_64)",
]

class BaseScraper:
    def __init__(self, base_url, headers=None, delay=1, max_retries=3, backoff_factor=2):
        self.base_url = base_url
        self.headers = headers or {"User-Agent": random.choice(USER_AGENTS)}
        self.delay = delay
        self.max_retries = max_retries
        self.backoff_factor = backoff_factor

    def get_soup(self, url):
        """Realiza la request con reintentos y devuelve el soup."""
        retries = 0
        while retries < self.max_retries:
            try:
                response = requests.get(url, headers=self.headers, timeout=10)
                if response.status_code == 200:
                    return BeautifulSoup(response.text, 'html.parser')
                else:
                    print(f"[WARN] Código {response.status_code} en {url}")
                    retries += 1
                    time.sleep(self.backoff_factor ** retries)
            except requests.RequestException as e:
                print(f"[ERROR] Fallo en {url}: {e}, reintentando...")
                retries += 1
                time.sleep(self.backoff_factor ** retries)
        raise Exception(f"[ERROR] Falló la request después de {self.max_retries} intentos: {url}")

    def wait(self, min_delay=None, max_delay=None):
        """Espera un tiempo aleatorio antes de la siguiente request."""
        if min_delay is not None and max_delay is not None:
            delay = random.uniform(min_delay, max_delay)
        else:
            delay = self.delay
        time.sleep(delay)

    def save_json(self, data, folder, filename):
        os.makedirs(folder, exist_ok=True)
        filepath = os.path.join(folder, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
