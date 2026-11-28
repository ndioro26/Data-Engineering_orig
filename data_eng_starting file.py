unmeaningful_words = ["the", "is", "at", "which", "on", "and", "a", "an", "in", "to", "of", "for", "with", "that", "this", "it", "as", "by", "from"]


def count_meaningful_words(search_term):
    words = search_term.split()
    meaningful_words= [word for word in words if word.lower() not in unmeaningful_words]
    return len(meaningful_words)

import time
import webbrowser
import pyautogui
import pytesseract
import cv2
import numpy as np

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


term= input("Enter search query: ")


new=2
tabUrl="http://google.com/search?q="

if count_meaningful_words(term) < 4:
    print("Please refine your search to be more specific.")
else:
    webbrowser.open(tabUrl+term,new=new);

time.sleep(5)

screenshots=[]

for i in range(1, 10):
    print(i)
    myscreenshot = pyautogui.screenshot()
    myscreenshot.save(f"screenshot{i}.png")
    screenshots.append(myscreenshot)
    pyautogui.scroll(-500)
    if i % 3 == 0:
        pyautogui.hotkey('ctrl', 'tab')
    time.sleep(2)
    print(f"Screenshot {i} taken and saved as screenshot{i}.png")   

screenshots_info=[]

for i, screenshot in enumerate(screenshots):
    text = pytesseract.image_to_string(screenshot)
    screenshots_info.append(text)


