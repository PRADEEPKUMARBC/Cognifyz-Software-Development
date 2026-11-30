# Interactive Web Scraper Using Python

## Project Overview

The Interactive Web Scraper is a Python-based command-line application that extracts useful information from websites.

It uses the Requests library to fetch website HTML content and BeautifulSoup to parse and extract information such as page titles, headings, and hyperlinks.

The application provides an interactive menu where users can enter a website URL and view the extracted information directly in the terminal.

## Features

- **Interactive Menu:** Allows users to scrape websites or exit the application.
- **URL Validation:** Checks whether the entered URL has a valid HTTP or HTTPS format.
- **Website Connection:** Connects to websites using the Requests library.
- **Page Title Extraction:** Retrieves the title of the website.
- **Heading Extraction:** Extracts H1, H2, and H3 headings.
- **Link Extraction:** Collects hyperlinks and their corresponding text.
- **Error Handling:** Handles connection errors, timeout errors, HTTP errors, and invalid requests.
- **Result Limiting:** Displays a maximum of 15 headings and 15 links.

## Technologies Used

- Python 3
- Requests
- BeautifulSoup4
- urllib.parse
- HTML Parsing

## Project Structure

```text
Interactive-Web-Scraper/
│
├── web_scraper.py
├── README.md
└── test_case.md
```

## Installation

### Step 1: Install Python

Make sure Python 3 is installed on your system.

Check the Python version:

```bash
python --version
```

### Step 2: Install Required Libraries

```bash
pip install requests beautifulsoup4
```

### Step 3: Run the Application

```bash
python web_scraper.py
```

## Application Menu

```text
========== Interactive Web Scraper =======

1. scrape a website.
2. Exit

Enter the choice:
```

## Sample Execution

### Example 1: Scraping a Website

```text
Enter the choice: 1

Enter a website URL: https://example.com

connecting to website.

======== WEBSITE DETAIL =======

Website URL: https://example.com
Page Title: Example Domain

========== HEADINGS ==========

- Example Domain

===== Links =====

More information: https://www.iana.org/domains/example

Scrapping completed successfully.
```

### Example 2: Invalid URL

```text
Enter the choice: 1

Enter a website URL: invalid-url

please enter a valid website URL!
```

### Example 3: Empty URL

```text
Enter the choice: 1

Enter a website URL:

URL cannot be empty.
```

### Example 4: Exit Application

```text
Enter the choice: 2

Web scraper closed successfully.
```

## How It Works

1. The user selects the website scraping option.
2. The application accepts a website URL.
3. The URL is validated using `urlparse()`.
4. Requests sends an HTTP GET request to the website.
5. BeautifulSoup parses the returned HTML content.
6. The application extracts:
   - Website title
   - H1, H2, and H3 headings
   - Hyperlinks and link text
7. The extracted information is displayed in the terminal.

## Libraries and Their Uses

| Library | Purpose |
|---|---|
| requests | Fetch website HTML content |
| BeautifulSoup | Parse HTML and extract information |
| urllib.parse | Validate and parse website URLs |

## Error Handling

The application handles the following errors:

- Invalid website URL.
- Website connection failure.
- Request timeout.
- HTTP errors such as 404 and 500.
- Other request-related exceptions.

## Limitations

- Extracts information from static HTML pages.
- Does not execute JavaScript.
- Displays only the first 15 headings and links.
- Some websites may block automated requests.
- Website access may depend on network connectivity.

## Future Enhancements

- Save scraped information into CSV or JSON files.
- Add support for multiple websites.
- Create a graphical user interface.
- Extract images and metadata.
- Add support for pagination.
- Display scraped results in a web dashboard.

## Learning Outcomes

- Understanding web scraping concepts.
- Working with HTTP requests.
- Parsing HTML documents.
- Extracting website information.
- Using Python third-party libraries.
- Implementing URL validation.
- Handling network-related exceptions.

## Author

**Pradeep Kumar**

Python Beginner Project – Interactive Web Scraper
