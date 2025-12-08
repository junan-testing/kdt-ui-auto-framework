#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/23 11:12
# @Author : LYH
# @File : conftest.py
# @IDE : PyCharm

"""
    根据实际需要编写需要的胶水文件
"""
import time

import pytest
from utils.driver_utils import get_driver
from utils.mysql_utils import execute_sql_file


# @pytest.fixture(scope="session")
# def data_init_and_destroy():
#     """
#         初始化数据和销毁;为了方便后面调试测试用例, 需要先保留数据排查问题, 可以先注释掉这部分代码;
#         多进程时，由于没有使用线程锁，使用session级别时，会出现频繁报错问题，建议多进程时，注释这一个函数，然后在run文件中引用数据初始化方法
#     """
#     # 数据初始化
#     execute_sql_file("./config/init_warehouse_area.sql", "INIT_WAREHOUSE_AREA")
#     execute_sql_file("./config/init_item_type.sql", "INIT_ITEM_TYPE")
#     yield
#     execute_sql_file("./config/destroy.sql", "DESTROY")


@pytest.fixture(scope="function")  # 因为要给单个函数去引用，所以不能加autouse=True;自动引用
def driver_handler():
    # 创建浏览器对象
    driver = get_driver()
    yield driver  # 作用是让测试用例可以使用driver对象

    driver.quit()  # 自动关闭改为手动关闭，防止测试用例执行失败，浏览器没有关闭


# 失败自动截图
# pytest_runtest_makereport是pytest内置的钩子函数，自动执行，用于生成测试用例的执行结果(skipped/passed/failed)
# @pytest.hookimpl(hookwrapper=True),表示可以前后夹击（自定义修改）
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # item：表示测试用例对象本身，包括测试类/参数化信息/标记/所在文件路径等,也包括下方截图需要用到的driver
    # call：表示测试用例执行过程信息，包括执行阶段，执行开始和结束时间，以及执行结果等
    outcome = yield  # 必须通过yield获取原始流程的结果
    res = outcome.get_result()  # 获取结果

    # 打印观察一下钩子函数的执行结果，发现执行前，执行中，执行后，执行结果，都是通过res对象获取的，会打印三次
    # print("---------------->", res)

    # 如果执行过程中发现失败了
    if res.when == "call" and res.failed:
        # 从测试用例对象中获取所有参数
        params = item.funcargs
        # print(params) #run.py执行后打印所有参数,发现包含了driver_handler参数，这里面包含的是初始化的driver，我们可以通过get方法获取driver对象
        driver = params.get("driver_handler")
        now_time = time.strftime("%Y-%m-%d-%H-%M-%S")
        png_name = f"./screenshot/失败截图_{params['case']['id']}_{params['case']['title']}_{now_time}.png"
        driver.save_screenshot(png_name)
