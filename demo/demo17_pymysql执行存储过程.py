#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/12/4 14:52
# @Author : LYH
# @File : demo17_pymysql执行存储过程.py
# @IDE : PyCharm

# 测试一下是否能调用存储过程
import pymysql

connection = pymysql.connect(
    host='192.168.11.130',
    port=3306,
    user='root',
    password='123456',
    database='wms',
    charset='utf8',
    autocommit=True
)

with connection.cursor() as cursor:
    cursor.callproc('TEST')

    result = cursor.fetchall()
    for row in result:
        print(row)

connection.close()