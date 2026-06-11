# 📚 Book Data Web Scraper

## Overview

Book Data Web Scraper is a Python-based automation project that extracts book information from an online bookstore using web scraping techniques. The scraper collects book titles, prices, and ratings, then stores the extracted data in a structured CSV file for further analysis and processing.

---

## Features

- Extracts book titles from the website

- Extracts book prices

- Extracts customer ratings

- Stores scraped data in CSV format

- Displays extracted data in the terminal

- Structured and reusable Python code

---

## Technologies Used

- Python
- Requests
- BeautifulSoup (bs4)
- CSV Module

---

## How to Run

### 1. Clone the Repository

```bash
git clone <repository-link>
```

### 2. Install Required Libraries

```bash
pip install requests beautifulsoup4
```

### 3. Run the Script

```bash
python web_scraper.py
```

### 4. View Output

The extracted data will be displayed in the terminal and saved automatically in:

```text
books_data.csv
```

---

## Output

The scraper generates a CSV file containing:

| Title | Price | Rating |
|---------|---------|---------|
| Book Name | £Price | Rating |

The CSV file can be opened in Excel, Google Sheets, or any spreadsheet software.

---

## Sample Output

### Terminal Output

```text
Title : A Light in the Attic
Price : £51.77
Rating : Three

--------------------------------------------------

Title : Tipping the Velvet
Price : £53.74
Rating : One
```

### CSV Output

Add your CSV output screenshot here.

```md
![CSV Output](output.png)
```

---

## Future Enhancements

- Scrape multiple pages automatically
- Export data to Excel (.xlsx) format
- Add publication details and availability status
- Implement data visualization using Python libraries
- Create a graphical user interface (GUI)
- Store data in a database for advanced analysis

---

## Author

Khushi Bhagat

---
