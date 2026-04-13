# LLM Review Analyzer

## 📌 Overview
This project is a Python-based application that scrapes product reviews, processes them, and uses an LLM to generate summaries and sentiment analysis.

## ⚙️ Features
- Scrapes product reviews (Amazon attempted)
- Cleans and preprocesses text
- Uses LLM (via LangChain ChatOpenAI) for:
  - Review summarization
  - Sentiment analysis
- Stores results in CSV format
- Handles API rate limits and errors

## 🔗 Product URL Used
https://www.amazon.in/product-reviews/B0F3G43ZN1

## ⚠️ Note on Scraping
Amazon uses strong anti-scraping mechanisms such as CAPTCHA and dynamic content loading. Due to this, direct scraping using requests and BeautifulSoup may fail.

To ensure demonstration of the full pipeline, I used a sample dataset of reviews. In a production environment, this can be solved using:
- Selenium (browser automation)
- Rotating proxies
- Official APIs (if available)

## 🚀 How to Run

# Install dependencies:
- pip install -r requirements.txt

# Add API key in .env:
- OPENAI_API_KEY=your_key

# Run:
- python main.py

# 📊 Output

The output is stored in output.csv containing:

- Author
- Rating
- Review
- LLM Summary + Sentiment

# 🧠 Design Choices
- Used LangChain for better LLM abstraction
- Modular structure (scraper, preprocess, llm)
- Added rate limiting to avoid API failures

# ⚠️ Limitations
- Amazon scraping may fail due to anti-bot protection
- Sample data used for demonstration
- Basic error handling (can be extended)