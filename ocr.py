import pyautogui
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Users\kusha\tesserect\tesseract.exe"
from PIL import Image
import re
while True:
    # OCR on screenshot
    img = Image.open("screenshot_1.png")
    text = pytesseract.image_to_string(img, lang="eng")
    keywords=["Editorial","&Companies",'© Description {1 Editorial | 4 Solutions | ) Submissions </> Code',"é *= ProblemList < >" ,'Example 1: Testcase | >_ Test Result', 'C++ Vv @ Auto EN 9D 7',  'Example 1:', 'Testcase | >_ Test Result'  ]
    count=0

    #print("Extracted Text:\n", text)

    # --- Filtering step ---
    # Very rough heuristic: titles on YouTube are usually long, not numbers, not 'views'
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    #print(lines)
    for line in lines:
        if keywords.__contains__(line):
            count+=1
    if count>=2:
        print("you are solving leetcode")
    else: 
        print("padhle chutiyo")
    #print(lines)
    # possible_titles = [
    #     line for line in lines 
    #     if len(line.split()) > 3 and not re.search(r"(views|Subscribe|like|Share)", line, re.I)
    # ]

    # print("\nPossible Video Titles:")
    # for t in possible_titles:
    #     print("-", t)
    #print(lines[4:6])

