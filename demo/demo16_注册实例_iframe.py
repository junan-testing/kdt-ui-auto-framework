#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/22 20:01
# @Author : LYH
# @File : demo16_注册实例_iframe.py
# @IDE : PyCharm
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

driver = webdriver.Chrome(service=Service(executable_path="C:/Program Files/Python310/Scripts/chromedriver.exe"))
driver.get(
    "file:///D:/22354/desktop/%E8%BD%AF%E4%BB%B6%E6%B5%8B%E8%AF%95/1-%E5%9F%BA%E7%A1%80%E5%85%A5%E9%97%A8%E8%AF%BE%E4%BB%B6/9-%E6%9C%80%E6%96%B0kdt%E7%9A%84ui%E8%87%AA%E5%8A%A8%E5%8C%96selenium+pytest%202025%E5%B9%B4%E7%89%88%E6%9C%AC/pagetest/%E6%B3%A8%E5%86%8C%E5%AE%9E%E4%BE%8B.html")

# e1=driver.find_element("xpath","//iframe[@name='myframe1']")
# driver.switch_to.frame(e1)
# driver.find_element("name", "userA").send_keys("123456")
# time.sleep(3)
# driver.switch_to.default_content()
# driver.switch_to.frame("myframe2")
# driver.find_element("id", "userA").send_keys("admin")
# time.sleep(3)
# driver.switch_to.default_content()
# driver.find_element("id", "userA").send_keys("hahaha")
# time.sleep(5)
# driver.save_screenshot("./1.png")

png = driver.get_screenshot_as_png()
with open("2.png", "wb") as f:
    f.write(png)
