from selenium import webdriver
import time
driver=webdriver.Chrome()
driver.get("https://www.google.com/")
print("browser stat")
urls=set()
try:
    while True:
        url=driver.current_url
        if url not in urls:
            with open("urls.txt","+a") as f:
                print(url)
                f.write(url)
                urls.add(url)
        time.sleep(1)
except KeyboardInterrupt:
    driver.__exit__