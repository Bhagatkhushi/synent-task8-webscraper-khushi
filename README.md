# Book Data Web Scraper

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

1. Clone or download the repository.

2. Install the required libraries:

```bash
pip install requests beautifulsoup4
```

3. Run the Python script:

```bash
python web_scraper.py
```

4. The scraper will:
   - Extract book titles, prices, and ratings from the website.
   - Display the extracted data in the terminal.
   - Save the data automatically in `books_data.csv`.

5. Open `books_data.csv` in Excel or any spreadsheet application to view the structured output.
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
![Terminal Output](output1.png)
![Terminal Output](output2.png)

### CSV Output

```md
![CSV Output](csv.png)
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
