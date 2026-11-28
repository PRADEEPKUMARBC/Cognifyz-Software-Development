import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse

# Fetch website information
def scrape_website(url):
    try:
        # check wheather the URL has valid format
        parsed_url = urlparse(url)

        if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
            print("please enter a valid website URL!")
            return

        print("\n connecting to website.")

        # send requests to website
        response = requests.get(
            url,
            timeout=10,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        response.raise_for_status()

        # Read HTML Content
        soup = BeautifulSoup(response.text, "html.parser")

        # Extract website title
        title = soup.title.get_text(strip=True) if soup.title else "Not title found."

        print("\n ======== WEBSITE DETAIL ======= ")
        print("Website URL: ", url)
        print("Page Title : ", title)

        # Extract headings
        print("\n ========== HEADINGS ========== ")

        headings = soup.find_all(["h1", "h2", "h3"])

        if headings:
            for heading in headings[:15]:
                print("-", heading.get_text(" ", strip=True))
        else:
            print("No Headings found.")

        # Extract links
        print("\n ===== Links ===== ")

        links = soup.find_all("a", href=True)

        if links:
            for link in links[:15]:
                link_text = link.get_text(" ", strip=True)
                link_url = link.get("href")

            if link_text:
                print(link_text, ":", link_url)

        else:
            print("No links found.")

        print("\n Scrapping completed successfully.")

    except requests.exceptions.Timeout:
        print("Error : website took too long to respond.")

    except requests.exceptions.ConnectionError:
        print("Error : Unable to connect to the website.")

    except requests.exceptions.HTTPError as error:
        print("HTTP Error:", error)


    except requests.exceptions.RequestException as error:
        print("Request Error:", error)

# Main application
def main():

        print(" ========== Interactive Web Scraper ======= ")

        while True:
            print("\n1. scrape a website.")
            print("2. Exit")

            choice = input("Enter the choice: ").strip()

            if choice == "1":
                url = input("Enter a website URL: ").strip()

                if not url:
                    print("URL cannot be empty.")
                    continue

                scrape_website(url)

            elif choice == "2":
                print("Web scraper closed successfully.")
                break

            else:
                print("Invalid choice ! Select 1 or 2.")

if __name__ == "__main__":
    main()