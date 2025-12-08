#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/12/5 15:28
# @Author : LYH
# @File : business_keywords.py
# @IDE : PyCharm

"""
    业务关键字,将登录等业务封装成关键字，方便调用
"""
import logging

from selenium.common import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from core.keywords import Keywords
from utils.keywords_utils import kw_step


class BusinessKeywords(Keywords):
    # 重写一个适合业务关键字定位的方法（因为excel传参格式的原因，需要把业务相关的数据一次性全传进来）
    def locate(self, by, value):
        wait = WebDriverWait(self.driver, 10)
        locator = by, value
        try:
            # 这里的EC指的是expected_conditions模块
            return wait.until(EC.presence_of_element_located(locator))
        except TimeoutException:
            logging.error(f"❌元素定位失败，元素信息为：{locator}")

    @kw_step
    def login(self, step):
        """
        封装登录操作
        step["data"]里面传数据，数据要写成{"username":"xx","password":"xxx","code":""}的格式
        """
        self.driver.get("http://192.168.11.130")
        # 数据处理，将字符串转换为键值对
        login_data = eval(step["data"])

        # 业务过程
        self.locate("xpath", "//input[@placeholder='账号']").send_keys(login_data["username"])
        self.locate("xpath", "//input[@placeholder='密码']").send_keys(login_data["password"])
        self.locate("xpath", "//input[@placeholder='验证码']").send_keys(login_data["code"])
        self.locate("xpath", "//span[.='登 录']").click()

    @kw_step
    def get_attribute(self, step):
        """
        获取元素属性值,常用语获取动态元素的某个属性值，以便于后续其他元素的定位（例如修改某项的名称时，子项的id属性是父项的某个属性的值）
        step["data"]写成{'保存到全局变量all中的变量名(key)':'要提取的属性名'}的格式;
        """
        # 解析数据;在只有一组键值对的情况下，可以用下面这种方法(迭代器)提取第一个键值对的key和value
        key, attribute_name = next(iter(eval(step["data"])))
        attribute_value = self.find(step).get_attribute(attribute_name)  # 这里主要还是靠excel里面书写的数据进行元素定位，所以还是用find()
        return key, attribute_value  # 返回键值对
