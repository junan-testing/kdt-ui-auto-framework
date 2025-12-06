#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/19 14:26
# @Author : LYH
# @File : 04.demo_访问百度并点击.py
# @IDE : PyCharm
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
service = Service(
    executable_path="C:/Program Files/Python310/Scripts/chromedriver.exe"
)
driver = webdriver.Chrome(options, service=service)

driver.get("https://www.baidu.com")
driver.find_element(By.ID, "chat-textarea").send_keys("12306")

time.sleep(5)
