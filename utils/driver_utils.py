#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/28 09:50
# @Author : LYH
# @File : driver_utils.py
# @IDE : PyCharm
import logging

from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from config.config import *
from selenium import webdriver


# 根据配置项实现: 创建哪种浏览器对象, 使用哪种驱动管理方式, 是否开启无头模式


def get_driver():
    driver = None  # 初始化驱动对象
    # 判断浏览器类型
    if BROWSER_TYPE == "chrome":
        driver = get_chrome_driver()
    if BROWSER_TYPE == "edge":
        driver = get_edge_driver()
    return driver


def get_chrome_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    # 是否开启无头模式
    options.add_argument("--headless") if HEADLESS else None

    # 判断是否使用远程浏览器驱动
    if DRIVER_TYPE == "local":
        service = Service(CHROME_DRIVER_PATH)
    else:
        service = Service(ChromeDriverManager().install())

    driver = webdriver.Chrome(options=options, service=service)
    logging.info("启动chrome浏览器成功")
    return driver


def get_edge_driver():
    options = webdriver.EdgeOptions()
    options.add_argument("--start-maximized")
    # 是否开启无头模式
    if HEADLESS:
        options.add_argument("--headless")

    # 判断是否使用远程浏览器驱动
    if DRIVER_TYPE == "local":
        service = Service(EDGE_DRIVER_PATH)
    else:
        service = Service(EdgeChromiumDriverManager().install())

    driver = webdriver.Edge(options=options, service=service)
    logging.info("启动edge浏览器成功")
    return driver
