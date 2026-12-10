<div align="center">

# 📚 Manhwa Webscraper

**A Python scraper that turns a manhwa site's "latest releases" feed into a clean, analysis-ready Excel spreadsheet.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-browser%20automation-43B02A?logo=selenium&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-HTML%20parsing-orange)
![pandas](https://img.shields.io/badge/pandas-data%20wrangling-150458?logo=pandas&logoColor=white)

</div>

---

## 📖 Overview

Manhwa sites publish new chapters constantly, but the information is spread across a busy, JavaScript-heavy front page. **Manhwa Webscraper** loads the page in a real browser, extracts every listed series with its recent chapters, and saves the result as a tidy table you can sort, filter and analyse.

For each chapter it collects:

| Column | Description | Example |
|---|---|---|
| `Title` | Series name | `SSS-Class Suicide Hunter` |
| `Chapter` | Chapter label | `Chapter 111` |
| `Date` | Relative release time shown on the site | `2 hours ago` |
| `URL` | Direct link to the chapter | `https://asuratoon.com/...` |

A sample of the output is included in [`Beautifulsoup/manhwa_data.xlsx`](Beautifulsoup/manhwa_data.xlsx).

---

## 🧠 How it works

```mermaid
flowchart LR
    A[Selenium opens Chrome] --> B[Wait for dynamic content]
    B --> C[Grab rendered page source]
    C --> D[BeautifulSoup parses series + chapters]
    D --> E[pandas DataFrame]
    E --> F[manhwa_data.xlsx]
```

1. **Selenium** launches Chrome and loads the page, so content rendered by JavaScript is available.
2. After the page has loaded, the **rendered HTML** is passed to **BeautifulSoup**.
3. The scraper finds each series block, reads the title, then loops over that series' chapter list to pull the chapter number, release time and link.
4. The records are assembled into a **pandas DataFrame** and exported to Excel.

---

## 🧰 Tech stack

- **Python 3**
- **Selenium** for browser automation and dynamic page loading
- **BeautifulSoup4** for HTML parsing
- **pandas** + **openpyxl** for data handling and Excel export

---

## 🚀 Getting started

### Prerequisites

- Python 3.x
- Google Chrome
- A matching [ChromeDriver](https://googlechromelabs.github.io/chrome-for-testing/) (see the note below)

### Installation

```bash
git clone https://github.com/d-trew/Manhwa_Webscraper.git
cd Manhwa_Webscraper

pip install selenium beautifulsoup4 pandas openpyxl
```

### Configure ChromeDriver

The script currently expects ChromeDriver at a fixed path. Open `Beautifulsoup/ManhwaScraper.py` and update this line to point at your own copy:

```python
driver_path = 'C:/webdrivers/chromedriver.exe'
```

### Run it

```bash
python Beautifulsoup/ManhwaScraper.py
```

A browser window will open, the page will be scraped, and `manhwa_data.xlsx` will be written to the folder you ran the command from.

---

## 📁 Project structure

```
.
└── Beautifulsoup/
    ├── ManhwaScraper.py   # The scraper
    └── manhwa_data.xlsx   # Example output
```

---

## ⚠️ Notes & limitations

- **Site-specific:** the scraper relies on the site's current HTML structure (CSS class names). If the site changes its layout, the selectors will need updating.
- **Relative dates:** the site shows times like "2 hours ago", so the `Date` column is stored as text rather than a timestamp.
- **Snapshot only:** each run captures the current front page; it doesn't track history between runs.

---

## ⚖️ Responsible use

This project is for learning and personal use. Please respect the target site's terms of service and `robots.txt`, keep request rates low, and don't redistribute scraped content.

## 📄 License

Released under the [MIT License](LICENSE).

## 👤 Author

**Daniel Trew**: [GitHub](https://github.com/d-trew) · [LinkedIn](https://www.linkedin.com/in/daniel-trew123/)
