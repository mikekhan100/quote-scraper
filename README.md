# Quote Scraper

A Python web scraper that collects quotes from [quotes.toscrape.com](http://quotes.toscrape.com), saves them to CSV format, and performs data analysis.

## 🎯 Project Purpose

This project demonstrates:
- Web scraping with BeautifulSoup
- HTTP requests handling
- Data manipulation with pandas
- CSV file operations
- Statistical analysis

## ✨ Features

- **Multi-page scraping**: Automatically scrapes multiple pages with pagination
- **Data extraction**: Collects quotes, authors, and tags
- **CSV export**: Saves data in a clean, structured format
- **Statistical analysis**: Generates insights about authors, tags, and quote lengths
- **Error handling**: Gracefully handles network errors and missing data

## 🛠️ Technologies Used

- **Python 3.x**
- **requests**: HTTP library for making web requests
- **BeautifulSoup4**: HTML parsing and navigation
- **pandas**: Data manipulation and analysis

## 📋 Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## 🚀 Installation

1. Clone the repository:
```bash
git clone https://github.com/mikekhan100/quote-scraper.git
cd quote-scraper
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

3. Install required packages:
```bash
pip install -r requirements.txt
```

## 💻 Usage

Run the scraper:
```bash
python scraper.py
```

The script will:
1. Scrape 5 pages from quotes.toscrape.com (50 quotes)
2. Save results to `quotes.csv`
3. Display analysis in the terminal

### Sample Output

```
Starting quote scraper...
Scraping page 1...
  Found 10 quotes
Scraping page 2...
  Found 10 quotes
...

Saved 50 quotes to quotes.csv

=== Quote Analysis ===
Total quotes: 50

Top 5 Authors:
  Albert Einstein: 3 quotes
  J.K. Rowling: 2 quotes
  ...

Top 10 Tags:
  inspirational: 15 occurrences
  life: 8 occurrences
  ...

Average quote length: 89.5 characters
```

## 📁 Project Structure

```
quote-scraper/
├── scraper.py          # Main scraper script
├── quotes.csv          # Output file (generated after running)
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## 🔍 How It Works

### 1. Fetching Web Pages
```python
def fetch_page(url):
    response = requests.get(url)
    if response.status_code == 200:
        return response.text
    else:
        raise Exception(f"Failed to fetch page: {response.status_code}")
```
Uses the `requests` library to make HTTP GET requests and retrieve HTML content.

### 2. Parsing HTML
```python
def parse_quotes(html):
    soup = BeautifulSoup(html, 'html.parser')
    quote_divs = soup.find_all('div', class_='quote')
    # Extract quote text, author, and tags
```
BeautifulSoup parses the HTML and extracts specific elements using CSS selectors.

### 3. Data Processing
```python
def analyse_quotes(quotes):
    df = pd.DataFrame(quotes)
    author_counts = df['author'].value_counts()
    # Generate statistics
```
Pandas converts the data into a DataFrame for easy analysis and CSV export.

## 📊 Output Format

The `quotes.csv` file contains three columns:

| quote | author | tags |
|-------|--------|------|
| "The world as we have..." | Albert Einstein | change, deep-thoughts, thinking |
| "It is our choices..." | J.K. Rowling | abilities, choices |

## 🎓 Skills Acquired

- **Web scraping fundamentals**: Using BeautifulSoup to navigate and extract data from HTML
- **HTTP requests**: Making GET requests and handling responses
- **Data structures**: Working with lists, dictionaries, and DataFrames
- **File I/O**: Writing data to CSV files with proper encoding
- **Data analysis**: Using pandas for statistical analysis and aggregation
- **Error handling**: Implementing try-except blocks for robust error management
- **List comprehensions**: Python's concise syntax for data transformation

## 🤝 Ethical Scraping Practices

This project demonstrates responsible web scraping:

- ✅ **Practice site**: Uses quotes.toscrape.com, explicitly designed for scraping practice
- ✅ **Respects robots.txt**: Follows website guidelines
- ✅ **Rate limiting**: Could be enhanced with delays between requests (see Future Improvements)
- ✅ **Error handling**: Gracefully handles failures without overwhelming the server
- ✅ **User-Agent**: Identifies the scraper appropriately

**Note**: Always check a website's Terms of Service and robots.txt before scraping. For production applications, prefer official APIs when available.

## 🚀 Future Improvements

- [ ] Add command-line arguments for customization (number of pages, output filename)
- [ ] Implement rate limiting with configurable delays
- [ ] Add support for multiple output formats (JSON, Excel)
- [ ] Create data visualizations (charts, word clouds)
- [ ] Add unit tests
- [ ] Implement logging for better debugging
- [ ] Add progress bar for long-running scrapes
- [ ] Support for filtering by author or tag

## 🐛 Troubleshooting

### Common Issues

**Issue**: `ModuleNotFoundError: No module named 'requests'`
**Solution**: Install dependencies with `pip install -r requirements.txt`

**Issue**: Network errors or timeouts
**Solution**: Check your internet connection. The script includes error handling that will display network-related errors.

**Issue**: Empty CSV file
**Solution**: Ensure quotes.toscrape.com is accessible. Check your firewall settings.

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👤 Author

**Michael Khan**
- GitHub: [@mikekhan100](https://github.com/mikekhan100)
- LinkedIn: [Michael Khan](https://linkedin.com/in/mikekhan100)

## 🙏 Acknowledgments

- [quotes.toscrape.com](http://quotes.toscrape.com) for providing a safe practice environment
- BeautifulSoup and pandas documentation
- The Python community

---

**Note**: This project is for educational purposes and portfolio demonstration. Always respect website terms of service and implement appropriate rate limiting for production use.
