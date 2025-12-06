#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/18 23:16
# @Author : LYH
# @File : 3.bowers_init.py
# @IDE : PyCharm

"""浏览器初始化"""
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager




options = webdriver.ChromeOptions()
options.add_argument("--windows-size=800,400")
options.add_argument("--start-maximized")
options.add_argument("headless")
service = Service(
    executable_path="C:/Program Files/Python310/Scripts/chromedriver.exe"
    # log_output="1.log"
)
driver = webdriver.Chrome(options=options, service=service)

driver.get("http://www.baidu.com")

time.sleep(5)
