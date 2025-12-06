#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/20 03:56
# @Author : LYH
# @File : demo8_注册A_xpath.py
# @IDE : PyCharm
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

driver = webdriver.Chrome(service=Service(executable_path="C:/Program Files/Python310/Scripts/chromedriver.exe"))

driver.get(
    "file:///D:/22354/desktop/%E8%BD%AF%E4%BB%B6%E6%B5%8B%E8%AF%95/1-%E5%9F%BA%E7%A1%80%E5%85%A5%E9%97%A8%E8%AF%BE%E4%BB%B6/9-%E6%9C%80%E6%96%B0kdt%E7%9A%84ui%E8%87%AA%E5%8A%A8%E5%8C%96selenium+pytest%202025%E5%B9%B4%E7%89%88%E6%9C%AC/pagetest/%E6%B3%A8%E5%86%8CA.html")
# driver.find_element("xpath", "/html/body/div/fieldset/form/p/input").send_keys("123456")
# driver.find_element("xpath", "//input").send_keys("admin")
# driver.find_element("xpath", "//input[@type='password']").send_keys("123456")
# driver.find_element("xpath", "//input[@placeholder='请输入密码']").send_keys("123456")
# driver.find_element("xpath", "//*[@placeholder='请输入密码']").send_keys("123456")
# driver.find_element("xpath", "//*[text()='新浪']").click()
# driver.find_element("xpath", "//*[.='新浪']").click()

# driver.find_element("xpath", "//*[contains(@placeholder,'用户名')]").send_keys("123465")
# driver.find_element("xpath", "//input[contains(@type,'pass')]").send_keys("123456")
time.sleep(2)
# driver.find_element("xpath", "//button[contains(.,'注')]").click()
driver.find_element("xpath", "//*[contains(@id,'userA') and contains(@name,'userA')]").send_keys("123456")
driver.find_element("xpath", "//input[contains(@type,'password') or contains(@placeholder,'密码')]").send_keys("123456")
time.sleep(2)
