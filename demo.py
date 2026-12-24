#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/12/8 18:25
# @Author : LYH
# @File : demo.py
# @IDE : PyCharm


"""
    调试创建物料成功这条用例，这条用例涉及到了，下拉框的选择，日期格式的选择，以及文件上传窗口的处理
"""
import time

from utils.driver_utils import get_driver

driver = get_driver()
# 登录
driver.get("http://your-wms-host")
driver.find_element("xpath", "//input[@placeholder='账号']").send_keys("admin")
driver.find_element("xpath", "//input[@placeholder='密码']").send_keys("change-me")
driver.find_element("xpath", "//input[@placeholder='验证码']").send_keys("2")
driver.find_element("xpath", "//span[.='登 录']").click()

# 点击菜单
time.sleep(2)
driver.find_element("xpath", "//span[.='物料']").click()
time.sleep(2)
driver.find_element("xpath", "//span[.='物料管理']").click()

# 点击新增
time.sleep(2)
driver.find_element("xpath", "//span[.='新增']").click()

# 输入编号和名称
time.sleep(2)
driver.find_elements("xpath", "//input[@placeholder='请输入编号']")[1].send_keys("TEST-ITEM1")
driver.find_elements("xpath", "//input[@placeholder='请输入名称']")[1].send_keys("TEST-物料1")

time.sleep(2)
# 选择分类
driver.find_elements("xpath", "//div[.='请选择分类']//input")[1].send_keys("TEST-")
driver.find_element("xpath", "//div[@class='vue-treeselect__menu']//label[.='TEST-二级-001']").click()

time.sleep(2)
# 选择有效期；能输入就选择输入，键入值；或者最简单的方式，选择此刻或者直接点确定
driver.find_element("xpath", "//input[@placeholder='选择有效期']").click()
time.sleep(2)
driver.find_elements("xpath", "//span[contains(., '确定')]")[2].click()

# 文件上传
time.sleep(2)
# #方法1，找到隐藏的真正的文件上传标签，并完成操作;注意上传文件只能是绝对路径
# driver.find_element("xpath", "//input[@type='file']").send_keys("D:/22354/Desktop/1.jpeg") #上传成功后，发现图片无法正常加载；分析是图片需要网络才能上传成功
# time.sleep(5) #加一个静态等待，等待上传完成

# 方法2:找到上传按钮， 使用pyautogui完成上传
driver.find_element("xpath", "//span[.='点击上传']").click()  # 点击按钮出发窗口弹出
import pyautogui

time.sleep(2)
pyautogui.hotkey("alt", "d")  # 选中地址栏
pyautogui.typewrite("D:/22354/desktop/")  # 输入文件路径
# 为什么要回车两次？ 因为上传文件时，第一次回车会自动选择输入框，再次回车才会对输入框内容进行跳转或选中
pyautogui.press("enter")  # 回车进入目录
pyautogui.press("enter")  # 回车进入目录
time.sleep(2)
pyautogui.hotkey("alt", "n")  # 跳转到文件名输入框
pyautogui.typewrite("1.jpeg")

pyautogui.press("enter")  # 回车上传文件
pyautogui.press("enter")  # 回车上传文件
time.sleep(10)  # 加一个静态等待，等待上传完成

# 点击确定按钮
driver.find_element("xpath", "//span[.='确 定']").click()
time.sleep(3)
