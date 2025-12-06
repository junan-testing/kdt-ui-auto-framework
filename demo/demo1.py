#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/18 18:41
# @Author : LYH
# @File : demo1.py
# @IDE : PyCharm

import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.edge.service import Service as EdgeService

# 导包chrome驱动管理器, 自动下载并缓存匹配的驱动包, 首次下载可能有点慢
from webdriver_manager.chrome import ChromeDriverManager
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# edge
# from webdriver_manager.microsoft import EdgeChromiumDriverManager
# driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))

# 打开百度首页
driver.get("https://www.baidu.com")

# 等待, 方便大家查看结果
time.sleep(5)