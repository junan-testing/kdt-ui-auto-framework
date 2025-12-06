#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/27 23:30
# @Author : LYH
# @File : allure_utils.py
# @IDE : PyCharm

import allure

# 初始化allure测试报告
def allure_init(case):
    allure.dynamic.feature(case["feature"])
    allure.dynamic.story(case["story"])
    allure.dynamic.title(f"[ID:{case['id']}]--{case['title']}")  # 为了让可读性更好，带上id