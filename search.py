"""
Your search logic lives here.

Each function receives the search term the user typed and must return a list
of dicts like:  {"title": str, "url": str | None, "snippet": str}

Replace the bodies with your own scripts as needed.
"""
import requests
import time
import webbrowser
from urllib.parse import quote_plus
import pyautogui
import pytesseract

unmeaningful_words = ["the", "is", "at", "which", "on", "and", "a", "an", "in", "to", "of", "for", "with", "that", "this", "it", "as", "by", "from"]


def count_meaningful_words(search_term):
    words = search_term.split()
    meaningful_words= [word for word in words if word.lower() not in unmeaningful_words]
    return len(meaningful_words)

def internet_search(search_term):
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    new = 2
    tabUrl = "https://www.google.com/search?q="

    webbrowser.open(tabUrl + quote_plus(search_term), new=new)
    time.sleep(5)  # wait for the tab to open and load

    screenshots = []
    results = []
    for i in range(1, 10):
        myscreenshot = pyautogui.screenshot()
        myscreenshot.save(f"screenshot{i}.png")
        screenshots.append(myscreenshot)
        pyautogui.scroll(-500)
        time.sleep(1)

    screenshots_info = []

    for i, screenshot in enumerate(screenshots, start=1):
        text = pytesseract.image_to_string(screenshot)
        screenshots_info.append(text)
        results.append({
            "title": f"Screenshot {i}",
            "url": None,
            "snippet": text
        })
        print(f"Read text from screenshot {i}")

    with open("results.txt", "w", encoding="utf-8") as f:
        for i, text in enumerate(screenshots_info, start=1):
            f.write(f"--- Screenshot {i} ---\n{text}\n")

    print("Done. Text saved to results.txt")

    return results

def ai_search(term):
    """
    Placeholder for AI search. Plug in your AI provider here, e.g.:

        from anthropic import Anthropic
        client = Anthropic()  # reads ANTHROPIC_API_KEY
        msg = client.messages.create(
            model="claude-sonnet-5-5",
            max_tokens=1024,
            messages=[{"role": "user", "content": term}],
        )
        answer = msg.content[0].text
        return [{"title": "AI Answer", "url": None, "snippet": answer}]
    """
    return [{
        "title": "AI Search (not configured)",
        "url": None,
        "snippet": f'You searched for "{term}". Edit ai_search() in search.py '
                   "to connect your AI model.",
    }]


def run_search(term, mode):
    if mode == "ai":
        return ai_search(term)
    return internet_search(term)


if __name__ == "__main__":
    term = input("Enter a search term: ")
    mode = input("Enter search mode (internet/ai): ").strip().lower()
    if count_meaningful_words(term) < 4:
        print("Please refine your search to be more specific.")
    else:
        results = run_search(term,mode=mode)
        for result in results:
            print(f"Title: {result['title']}")
            print(f"URL: {result['url']}")
            print(f"Snippet: {result['snippet']}\n")
    
