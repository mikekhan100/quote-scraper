import requests
from bs4 import BeautifulSoup
import pandas as pd

def fetch_page(url):
    """Fetch a webpage and return the HTML content"""
    response = requests.get(url)
    # Check if request was successful
    if response.status_code == 200:
        return response.text
    else:
        raise Exception(f"Failed to fetch page: {response.status_code}")
    

def parse_quotes(html):
    """
    Parse HTML and extract quotes with their authors and tags
    
    Args:
        html (str): HTML content to parse
        
    Returns:
        list: list of dictionaries containing quote data
    """
    soup = BeautifulSoup(html, 'html.parser')
    quotes = []

    # Find all quote containers
    quote_divs = soup.find_all('div', class_='quote')

    for quote_div in quote_divs:
        # Extract the text
        text = quote_div.find('span', class_='text').get_text()
        author = quote_div.find('small', class_='author').get_text()

        # Extract tags
        tag_elements = quote_div.find_all('a', class_='tag')
        tags = [tag.get_text() for tag in tag_elements]

        quotes.append({
            'quote': text,
            'author': author,
            'tags': ', '.join(tags) # Join tags into a comma-separated string
        })

    return quotes


def scrape_multiple_pages(base_url, num_pages=5):
    """
    Scrape multiple pages of quotes
    
    Args:
        base_url (str): Base URL of the site
        num_pages (int): Number of pages to scrape
        
    Returns:
        list: All quotes from all pages
    """
    all_quotes = []

    for page_num in range(1, num_pages + 1):
        url = f"{base_url}/page/{page_num}/"
        print(f"Scraping page {page_num}...")
        
        try:
            html = fetch_page(url)
            quotes = parse_quotes(html)
            all_quotes.extend(quotes)
            print(f"Found {len(quotes)} quotes")
        except Exception as e:
            print(f"Error scraping page {page_num}: {e}")
            break

    return all_quotes


def save_to_csv(quotes, filename='quotes.csv'):
    """
    Save quotes to a CSV file
    
    Args:
        quotes (list): List of quote dictionaries
        filename (str): Output CSV filename
    """
    # Convert list of dictionaries to DataFrame table
    df = pd.DataFrame(quotes)

    # Save DataFrame to CSV
    df.to_csv(filename, index=False, encoding='utf-8')
    print(f"\nSaved {len(quotes)} quotes to {filename}")


def analyse_quotes(quotes):
    """
    Generate statistics from the quotes data
    
    Args:
        quotes (list): List of quote dictionaries
    """
    df = pd.DataFrame(quotes)

    print("\n=== Quote Analysis ===")
    print(f"Total quotes: {len(df)}")
    
    # Most quoted authors
    print("\nTop 5 Authors:")
    author_counts = df['author'].value_counts().head(5)
    for author, count in author_counts.items():
        print(f"  {author}: {count} quotes")
    
    # Most common tags
    print("\nTop 10 Tags:")
    # Split tags and flatten the list
    all_tags = []
    for tags_string in df['tags']:
        tags = tags_string.split(', ')
        all_tags.extend(tags)

    tag_series = pd.Series(all_tags)
    tag_counts = tag_series.value_counts().head(10)
    for tag, count in tag_counts.items():
        print(f"  {tag}: {count} occurrences")

    # Average quote length
    df['quote_length'] = df['quote'].str.len()
    avg_length = df['quote_length'].mean()
    print(f"\nAverage quote length: {avg_length:.1f} characters")


def main():
    """Main function to run the scraper and analysis"""
    print("Starting quote scraper...")

    base_url = "http://quotes.toscrape.com"

    # Scrape quotes from multiple pages
    quotes = scrape_multiple_pages(base_url, num_pages=5)

    if not quotes:
        print("No quotes found!")
        return
    
    # Save quotes to CSV
    save_to_csv(quotes)

    # Analyse the data
    analyse_quotes(quotes)


if __name__ == "__main__":
    main()