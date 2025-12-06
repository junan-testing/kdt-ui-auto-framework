#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/12/2 14:22
# @Author : LYH
# @File : keywords_utils.py
# @IDE : PyCharm

"""
    针对关键字驱动的测试报告和日志写入步骤，定义一个装饰器工具
"""
import logging

import allure


# 定义装饰器
def kw_step(func):
    def wrapper(self, step):
        # 记录allure步骤
        with allure.step(f"第{step['step_num']}步: {step['step_name']}"):
            logging.info(
                f"第{step['step_num']}步: {step['step_name']} - 元素({step['by']},{step['value']}) - 数据({step['data']}) -索引({step['index']})")
            # 调用被装饰函数，也就是原函数
            return func(self, step)

    # 返回包装后的函数
    return wrapper


if __name__ == '__main__':
    # 调用装饰器
    @kw_step
    def test_step(self, step):
        print(step)
