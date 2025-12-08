#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/23 11:17
# @Author : LYH
# @File : config.py
# @IDE : PyCharm

"""公共配置信息"""
import os

# 测试用例文件配置
BASE_FILE_PATH = os.path.dirname(os.path.dirname(__file__))  # 获取项目根目录地址
FILE_PATH = BASE_FILE_PATH + "/data/wms_UI自动化用例.xlsx"  # 设置绝对路径

# driver相关配置项
# 浏览器类型: chrome/edge
BROWSER_TYPE = "chrome"
# 使用哪种浏览器驱动管理方式: local/ remote ;local是指本地，remote是指远程
DRIVER_TYPE = "local"
# 本地浏览器驱动路径
CHROME_DRIVER_PATH = BASE_FILE_PATH + "/driver/chromedriver.exe"
EDGE_DRIVER_PATH = BASE_FILE_PATH + "/driver/msedgedriver.exe"
# 是否开启无头模式: True/False
HEADLESS = False

# mysql配置
DB_HOST = "192.168.11.130"
DB_PORT = 3306
DB_NAME = "wms"
DB_USER = "root"
DB_PASSWORD = "123456"

# 多进程开关;调试执行时，最好不要开
MULTI_PROCESS = True