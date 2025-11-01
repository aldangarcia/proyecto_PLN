#Estructura del proyecto 
ProyectoPLN/
├─ preprocess.py
├─ acquire.py
├─ requirements.txt
├─ config/
│  └─ exchange_rates_fallback.json
├─ scrapers/
│  ├─ _init_.py
│  ├─ base_scraper.py
│  ├─ ahorramas_scraper.py
│  └─ eljamon_scraper.py
├─ processors/
│  ├─ _init_.py
│  ├─ loader.py
│  ├─ validators.py
│  └─ normalizer.py
├─ utils/
│  ├─ _init_.py
│  ├─ parsers.py
│  ├─ units.py
└─ raw/
   ├─ ahorramas/
   └─ eljamon/
