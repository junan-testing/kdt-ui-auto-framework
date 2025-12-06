#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/20 20:00
# @Author : LYH
# @File : demo14_注册A_浏览器基本操作.py
# @IDE : PyCharm
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome(service=Service(executable_path="C:/Program Files/Python310/Scripts/chromedriver.exe"))
driver.get(
    "file:///D:/22354/desktop/%E8%BD%AF%E4%BB%B6%E6%B5%8B%E8%AF%95/1-%E5%9F%BA%E7%A1%80%E5%85%A5%E9%97%A8%E8%AF%BE%E4%BB%B6/9-%E6%9C%80%E6%96%B0kdt%E7%9A%84ui%E8%87%AA%E5%8A%A8%E5%8C%96selenium+pytest%202025%E5%B9%B4%E7%89%88%E6%9C%AC/pagetest/%E6%B3%A8%E5%86%8CA.html")


# driver.implicitly_wait(8)
# e1=driver.find_element("xpath", "//input[contains(@placeholder,'延时')]")

# driver.implicitly_wait(5)

# waite=WebDriverWait(driver,8)
# waite.until(EC.presence_of_element_located(("xpath", "//input[contains(@placeholder,'延时')]")))
# print(waite.until(EC.title_is("注册A")))
def find(by, value):
    waite = WebDriverWait(driver, 8)
    locator = (by, value)
    return waite.until(EC.presence_of_element_located(locator))


find("xpath", "//input[contains(@placeholder,'延时')]").send_keys("admin")
time.sleep(4)
