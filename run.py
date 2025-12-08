#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/23 11:23
# @Author : LYH
# @File : run.py
# @IDE : PyCharm
import os

# --alluredir ./report/test

import pytest

from config.config import MULTI_PROCESS
from utils.mysql_utils import execute_sql_file

if __name__ == "__main__":
    # 由于多进程模式下，会多次初始化数据导致用例执行频繁报错，文件锁的方式过于复杂，这里使用最简单的实现方式，手动执行初始化逻辑
    #调试执行时，注释下面三行
    execute_sql_file("./config/init_warehouse_area.sql", "INIT_WAREHOUSE_AREA")
    execute_sql_file("./config/init_item_type.sql", "INIT_ITEM_TYPE")
    execute_sql_file("./config/destroy.sql", "DESTROY")

    if MULTI_PROCESS:
        # 多进程执行(4个进程)
        # pytest.main( ["-vs", "-n4", "./testcases/test_runner.py", "--alluredir", "./report/json_report", "--clean-alluredir"])
        # 自动匹配进程数
        pytest.main(
            ["-vs", "-nauto", "./testcases/test_runner.py", "--alluredir", "./report/json_report", "--clean-alluredir"])
    else:
        # 单进程执行
        pytest.main(["-vs", "./testcases/test_runner.py", "--alluredir", "./report/json_report", "--clean-alluredir"])
    os.system("allure generate ./report/json_report -o ./report/html_report --clean")
