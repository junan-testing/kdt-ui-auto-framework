#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/12/4 15:02
# @Author : LYH
# @File : mysql_utils.py
# @IDE : PyCharm
from itertools import product

import pymysql
import sqlparse
from config.config import *


def get_conn():
    conn = pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        charset="utf8mb4",
        autocommit=True
    )
    return conn

    # with conn.cursor() as cursor:
    #     # 调用存储过程
    #     cursor.callproc("TEST")
    #
    #     # 获取结果
    #     result = cursor.fetchall()
    #     for row in result:
    #         print(row)
    # conn.close()


def execute_sql_file(file_path, procedure_name):
    """
    执行SQL文件中的语句
    """
    conn = get_conn()
    with open(file_path, "r", encoding="utf-8") as f:
        sql = f.read()
        # 使用sqlparse来拆分sql语句（能识别存储过程中的BEGIN……END……），返回对象是一个列表
        statements = sqlparse.split(sql)

        # 打印调试解析后的SQL语句
        # print(statements)
        with conn.cursor() as cursor:
            for statement in statements:
                cursor.execute(statement)
            cursor.callproc(procedure_name)

            # 打印调试结果
            result = cursor.fetchall()
            for row in result:
                print(row)

    conn.close()

#直接运行这个文件时，先清理测试数据，再初始化数据，方便调试测试用例的执行
if __name__ == '__main__':
    # 销毁测试数据
    execute_sql_file("../config/ destroy.sql", "DESTROY")
    execute_sql_file("../config/init_warehouse_area.sql", "INIT_WAREHOUSE_AREA")
    execute_sql_file("../config/init_item_type.sql", "INIT_ITEM_TYPE")

