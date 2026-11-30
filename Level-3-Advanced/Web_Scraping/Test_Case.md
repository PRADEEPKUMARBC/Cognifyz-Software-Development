# Test Cases – Interactive Web Scraper

## 1. Introduction

This document contains test cases for verifying the functionality of the Interactive Web Scraper developed using Python.

The testing focuses on URL validation, website connectivity, HTML parsing, data extraction, and exception handling.

## 2. Test Environment

| Component | Details |
|---|---|
| Programming Language | Python 3 |
| Operating System | Windows |
| Libraries | Requests, BeautifulSoup4 |
| Testing Type | Manual Testing |
| Application Type | Command-Line Application |

## 3. Test Cases

### TC01 – Launch the Application

**Objective:** Verify that the application starts successfully.

**Test Input:** Run `python web_scraper.py`.

**Expected Result:** The interactive menu should be displayed.

```text
========== Interactive Web Scraper =======

1. scrape a website.
2. Exit
```

**Status:** Pass / Fail

---

### TC02 – Scrape a Valid Website

**Objective:** Verify that the application can connect to a valid website.

**Test Input:**

```text
https://example.com
```

**Expected Result:**
- Website connection should succeed.
- Website title should be extracted.
- Headings should be displayed if available.
- Links should be displayed if available.

**Expected Output:**

```text
======== WEBSITE DETAIL =======

Website URL: https://example.com
Page Title: Example Domain
```

**Status:** Pass / Fail

---

### TC03 – Enter an Invalid URL

**Objective:** Verify that invalid URLs are rejected.

**Test Input:**

```text
invalid-url
```

**Expected Output:**

```text
please enter a valid website URL!
```

**Status:** Pass / Fail

---

### TC04 – Enter an Empty URL

**Objective:** Verify that the application handles empty URL input.

**Test Input:**

```text
(empty input)
```

**Expected Output:**

```text
URL cannot be empty.
```

**Status:** Pass / Fail

---

### TC05 – Extract Website Title

**Objective:** Verify that the application extracts the website title correctly.

**Test Input:**

```text
https://example.com
```

**Expected Output:**

```text
Page Title: Example Domain
```

**Status:** Pass / Fail

---

### TC06 – Extract Website Headings

**Objective:** Verify that H1, H2, and H3 headings are extracted.

**Test Input:** A website containing H1, H2, and H3 HTML elements.

**Expected Result:**
- Extract H1 headings.
- Extract H2 headings.
- Extract H3 headings.
- Display a maximum of 15 headings.

**Status:** Pass / Fail

---

### TC07 – Extract Website Links

**Objective:** Verify that hyperlinks are extracted from the website.

**Test Input:** A website containing anchor tags with valid href attributes.

**Expected Result:**
- Extract link text.
- Extract hyperlink URLs.
- Display a maximum of 15 links.

**Status:** Pass / Fail

---

### TC08 – Handle Website Timeout

**Objective:** Verify that the application handles websites that take too long to respond.

**Test Condition:** Simulate a request timeout.

**Expected Output:**

```text
Error : website took too long to respond.
```

**Status:** Pass / Fail

---

### TC09 – Handle Connection Error

**Objective:** Verify that the application handles network connection failures.

**Test Condition:** Simulate an unavailable website or network connection.

**Expected Output:**

```text
Error : Unable to connect to the website.
```

**Status:** Pass / Fail

---

### TC10 – Handle HTTP Errors

**Objective:** Verify that HTTP errors are handled properly.

**Test Input:** A website that returns an HTTP error, such as 404 Not Found.

**Expected Result:** The application should display the HTTP error.

**Expected Output:**

```text
HTTP Error: 404 Client Error
```

**Status:** Pass / Fail

---

### TC11 – Select an Invalid Menu Option

**Objective:** Verify that invalid menu choices are handled.

**Test Input:**

```text
Enter the choice: 5
```

**Expected Output:**

```text
Invalid choice ! Select 1 or 2.
```

**Status:** Pass / Fail

---

### TC12 – Exit the Application

**Objective:** Verify that the application exits successfully.

**Test Input:**

```text
Enter the choice: 2
```

**Expected Output:**

```text
Web scraper closed successfully.
```

**Status:** Pass / Fail

---

## 4. Test Summary

| Test Case | Functionality | Expected Status |
|---|---|---|
| TC01 | Application Launch | Pass |
| TC02 | Valid Website Scraping | Pass |
| TC03 | Invalid URL | Pass |
| TC04 | Empty URL | Pass |
| TC05 | Title Extraction | Pass |
| TC06 | Heading Extraction | Pass |
| TC07 | Link Extraction | Pass |
| TC08 | Timeout Handling | Pass |
| TC09 | Connection Error Handling | Pass |
| TC10 | HTTP Error Handling | Pass |
| TC11 | Invalid Menu Option | Pass |
| TC12 | Exit Application | Pass |

**Note:** These are expected test results. Change the status to Pass or Fail after executing each test.

## 5. Conclusion

The test cases cover the major functionalities of the Interactive Web Scraper, including website connectivity, URL validation, HTML content extraction, and exception handling.

The testing process helps ensure that the application can retrieve and display website information while handling common errors appropriately.
