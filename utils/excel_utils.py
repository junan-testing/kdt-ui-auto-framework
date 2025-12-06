#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/23 05:07
# @Author : LYH
# @File : excel_utils.py
# @IDE : PyCharm

"""
    读取excel文件中的测试用例，并进行解析
"""

import openpyxl

from config.config import *


def read_excel(file_path=FILE_PATH):
    wb = openpyxl.load_workbook(file_path)

    data_list = []
    # 先不管执不执行，先把所有用例都读取出来，然后再进行筛选，合格的用例再添加到data_list中
    all_cases = []
    # 定义当前用例数据，组织处理每一条用例数据的问题
    current_case = None
    # st = wb[sheet_name]  # 当前拿的只是单个sheet表的数据，不符合要求
    # 循环去读取所有sheet表的数据
    for st in wb.worksheets:
        keys = [cell.value for cell in st[2]]
        for row in st.iter_rows(values_only=True, min_row=3):
            dict_data = dict(zip(keys, row))
            # 只要id 不为 None, 代表这是一条新用例
            if dict_data["id"]:
                # 组织测试用例的过程
                current_case = {
                    "id": dict_data["id"],
                    "feature": dict_data["feature"],
                    "story": dict_data["story"],
                    "title": dict_data["title"],
                    "steps": [
                        {
                            "step_num": dict_data["step_num"],
                            "step_name": dict_data["step_name"],
                            "keyword": dict_data["keyword"],
                            "by": dict_data["by"],
                            "value": dict_data["value"],
                            "data": dict_data["data"],
                            "index": dict_data["index"]
                        }
                    ],
                    "is_true": dict_data["is_true"]
                }
                # 临时存起来，存到all_caces中
                all_cases.append(current_case)
            # id 为 None 的情况下一般就是步骤了, 确保有当前用例数据的情况下(重点，所以用elif), 把步骤添加进去
            elif current_case is not None:
                current_case["steps"].append(
                    {
                        "step_num": dict_data["step_num"],
                        "step_name": dict_data["step_name"],
                        "keyword": dict_data["keyword"],
                        "by": dict_data["by"],
                        "value": dict_data["value"],
                        "data": dict_data["data"],
                        "index": dict_data["index"]
                    }
                )
    # 过滤用例数，只保留is_true的为TRUE的用例
    data_list = [case for case in all_cases if case["is_true"]]
    # print(all_cases)
    # print(data_list)
    wb.close()
    return data_list


if __name__ == '__main__':
    print(read_excel())
