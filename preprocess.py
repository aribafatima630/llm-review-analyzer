import re

def clean_text(text):
    text = text.encode("utf-8", "ignore").decode()
    text = re.sub(r"\s+", " ", text)
    return text.strip()