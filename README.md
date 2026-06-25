# 📚 Web Scraping + Database — Books

A web scraping project built in Python using a Jupyter Notebook. It extracts book data from a website and stores it in a PostgreSQL database, with the scraped data also saved locally as a JSON file.

---

## 🔍 What It Does

- Scrapes book listings from a website using **BeautifulSoup** and **requests**
- Extracts data such as title, price, rating, and availability
- Stores the results in a **PostgreSQL** database using **psycopg2**
- Exports the data to `libros.json` as a local backup

---

## 🛠️ Technologies

- **Python 3**
- **requests** — sends HTTP requests to the target website
- **BeautifulSoup4 / bs4** — parses and extracts data from HTML
- **psycopg2** — connects to and inserts data into PostgreSQL
- **Jupyter Notebook** — interactive development environment

---

## ⚙️ Installation

Install the dependencies from the requirements file:

```bash
pip install -r requirements.txt
```

Contents of `requirements.txt`:
```
requests
beautifulsoup4
psycopg2
bs4
```

You also need a running **PostgreSQL** instance. Update the connection credentials inside the notebook before running.

---

## ▶️ How to Run

```bash
jupyter notebook scrap.ipynb
```

Run the cells in order. The notebook will scrape the data, store it in the database, and export `libros.json`.

---

## 📁 Project Structure

```
scrapping_DB/
├── scrap.ipynb        # Main scraping notebook
├── libros.json        # Exported scraped data
├── requirements.txt   # Project dependencies
└── .gitignore
```

---

*Project developed as part of the Penguin Academy backend development curriculum.*
