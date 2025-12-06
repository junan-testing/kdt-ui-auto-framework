#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/23 11:23
# @Author : LYH
# @File : run.py
# @IDE : PyCharm
import os

# --alluredir ./report/test

import pytest

if __name__ == "__main__":
    # 多进程执行
    # pytest.main( ["-vs", "-n4", "./testcases/test_runner.py", "--alluredir", "./report/json_report", "--clean-alluredir"])
    # 自动匹配进程数
    # pytest.main(["-vs", "-nauto", "./testcases/test_runner.py", "--alluredir", "./report/json_report", "--clean-alluredir"])

    # 单进程执行
    pytest.main(["-vs", "./testcases/test_runner.py", "--alluredir", "./report/json_report", "--clean-alluredir"])

    os.system("allure generate ./report/json_report -o ./report/html_report --clean")
