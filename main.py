# pip install requests
# pip install beautifulsoup4
import time
import requests
from bs4 import BeautifulSoup

url = "https://maqollar.uz/"
for num in range(2,250):
    page = requests.get(url)
    # print(page.status_code) # 200
    # print(page.text) #
    url += f"page/{num}"
    soup = BeautifulSoup(page.text, "html.parser")
    divs = soup.find_all("div", class_="frame-content")
    for m in divs:
        for i in m.find_all("h2", class_="proverb-uzbek"):
            text = i.text.strip().replace("—","")
            with open("maqollar.txt", "+a", encoding="utf-8") as file:
                file.write(text)
                print("Success !")
        time.sleep(1)
