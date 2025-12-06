import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

driver=webdriver.Chrome(service=Service("C:\Program Files\Python310\Scripts\chromedriver.exe"))

driver.get("https://www.baidu.com")

time.sleep(5)