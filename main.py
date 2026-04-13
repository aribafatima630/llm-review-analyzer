import pandas as pd
from scraper import scrape_reviews
from preprocess import clean_text
from llm import summarize_review

def main():
    # url = "https://www.amazon.in/product-reviews/B0F3G43ZN1"

    # print("Scraping reviews...")
    # reviews = scrape_reviews(url)

    #   using sample reviews
    reviews = [
    {"text": "Amazing product, battery life is great and very durable.", "rating": "5", "author": "Amit"},
    {"text": "Average quality, expected better performance for the price.", "rating": "3", "author": "Riya"},
    {"text": "Not worth the money, stopped working after a week.", "rating": "1", "author": "Rahul"},
    {"text": "Good value for money, decent performance and build quality.", "rating": "4", "author": "Sneha"},
    {"text": "Excellent product, highly recommend it to others.", "rating": "5", "author": "Karan"}
]

    results = []

    for r in reviews:
        clean = clean_text(r["text"])
        summary = summarize_review(clean)

        results.append({
            "author": r["author"],
            "rating": r["rating"],
            "review": clean,
            "summary": summary
        })

    df = pd.DataFrame(results)
    df.to_csv("output.csv", index=False)

    print("Done! Saved to output.csv")

if __name__ == "__main__":
    main()