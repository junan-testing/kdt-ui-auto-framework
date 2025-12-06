#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/19 21:55
# @Author : LYH
# @File : demo5_注册A.py
# @IDE : PyCharm
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

driver = webdriver.Chrome(service=Service(executable_path="C:/Program Files/Python310/Scripts/chromedriver.exe"))
driver.get(
    "file:///D:/22354/desktop/%E8%BD%AF%E4%BB%B6%E6%B5%8B%E8%AF%95/1-%E5%9F%BA%E7%A1%80%E5%85%A5%E9%97%A8%E8%AF%BE%E4%BB%B6/9-%E6%9C%80%E6%96%B0kdt%E7%9A%84ui%E8%87%AA%E5%8A%A8%E5%8C%96selenium+pytest%202025%E5%B9%B4%E7%89%88%E6%9C%AC/pagetest/%E6%B3%A8%E5%86%8CA.html")

# driver.find_element(By.ID,"userA").send_keys("admin")
# driver.find_element(By.ID,"passwordA").send_keys("123456")
element = driver.find_element("id", "userA")
element.send_keys("admin")

# driver.find_element("id","passwordA").send_keys("123465")
driver.find_element("name", "passwordA").send_keys("123456")

driver.find_element("class name", "telA").send_keys("18888881277")

driver.find_element("class name","emailA").send_keys("123@456789.com")

time.sleep(3)

driver.find_element("tag name", "button").click()

time.sleep(5)
