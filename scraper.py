import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept-Language": "en-US,en;q=0.9"
}

def scrape_reviews(url):
    reviews_data = []

    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.text, "html.parser")

    reviews = soup.find_all("div", {"data-hook": "review"})

    for review in reviews:
        try:
            text = review.find("span", {"data-hook": "review-body"}).text.strip()
            rating = review.find("i", {"data-hook": "review-star-rating"}).text.strip()
            author = review.find("span", class_="a-profile-name").text.strip()

            reviews_data.append({
                "text": text,
                "rating": rating,
                "author": author
            })
        except:
            continue

    return reviews_data