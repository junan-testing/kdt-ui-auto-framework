#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/23 09:41
# @Author : LYH
# @File : keywords.py
# @IDE : PyCharm

"""
    定义关键字操作文件
"""
import logging
import os
import time

import allure
from selenium.common import TimeoutException
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains, Keys

from demo.demo5_注册A import element
from utils.keywords_utils import kw_step


class Keywords:

    def __init__(self, driver):
        self.driver = driver

    # 基础操作
    def find(self, step):
        """查找元素"""
        wait = WebDriverWait(self.driver, 10)
        locator = step["by"], step["value"]
        try:
            # 如果索引为None，则定位单个元素，如果索引不为None，则定位一组元素
            if step["index"] is None:
                return wait.until(EC.presence_of_element_located(locator))
            else:
                return wait.until(EC.presence_of_all_elements_located(locator))[step["index"]]
        except TimeoutException:
            logging.error(f"❌元素定位失败，元素信息为：{locator}")

    # 核心操作关键字
    @kw_step
    def open(self, step):
        """打开网址"""
        self.driver.get(step['data'])

    @kw_step
    def click(self, step):
        """点击元素"""
        # self.driver.find_element(step['by'], step['value']).click()
        self.find(step).click()

    @kw_step
    def input(self, step):
        """输入文本"""
        # self.driver.find_element(step['by'], step['value']).send_keys(step['data'])
        self.find(step).send_keys(step['data'])

    @kw_step
    def clear(self, step):
        """清空文本"""
        # self.driver.find_element(step['by'], step['value']).clear()
        self.find(step).clear()

    @kw_step
    def wait(self, step):
        """等待"""
        time.sleep(step['data'])

    @kw_step
    def shot(self, step):
        """
            截图
            值得注意的是，弹出框会影响焦点，弹出框后会导致失焦, 就不能触发截图操作了，要么关闭弹窗，要么就舍弃掉弹窗的操作
        """
        now_time = time.strftime("%Y-%m-%d-%H-%M-%S")
        png = self.driver.get_screenshot_as_png()
        allure.attach(
            png,
            f"第{step['step_num']}步_{now_time}.png",  # 附件名字
            allure.attachment_type.PNG  # 附件类型
        )

    # 浏览器基本操作: 刷新, 前进, 后退, 根据句柄把焦点切换到指定窗口
    @kw_step
    def refresh(self, step):  # 因为@kw_step装饰器需要step参数来告诉测试报告和日志是第几步，所以需要传入step参数
        """刷新"""
        self.driver.refresh()

    @kw_step
    def forward(self, step):
        """前进"""
        self.driver.forward()

    @kw_step
    def back(self, step):
        """后退"""
        self.driver.back()

    @kw_step
    def switch_to_window(self, step):
        """切换到指定窗口(根据句柄的索引来切换的,索引从0开始)"""
        handles = self.driver.window_handles
        self.driver.switch_to.window(handles[step['data']])

    # 下拉框操作: 通过文本选择, 通过值选择
    @kw_step
    def select_by_text(self, step):
        """通过文本选择"""
        select = Select(self.find(step))
        select.select_by_visible_text(step['data'])

    @kw_step
    def select_by_value(self, step):
        """通过值选择"""
        select = Select(self.find(step))
        select.select_by_value(step['data'])

    # 弹出框操作: 接受, 拒绝
    @kw_step
    def accept_alert(self, step):
        """接受弹窗"""
        self.driver.switch_to.alert.accept()

    @kw_step
    def dismiss_alert(self, step):
        """拒绝弹窗"""
        self.driver.switch_to.alert.dismiss()

    # 滚动条操作: 滚动 和 js 执行操作
    @kw_step
    def scroll_to(self, step):
        """
        滚动（传入的是滚动的距离，单位是px，第一个参数是x轴滚动，第二个参数是y轴滚动）
        这里需要滚动到绝对定位的位置
        step['data']要写成{"x": 100, "y": 1000}的形式
        """
        # 容易忽略的问题是，这里eval()可以把字符串转化成字典
        position_dict = eval(step['data'])
        js = f"window.scrollTo({position_dict['x']}, {position_dict['y']});"  # 注意加个分号表示js语句结束
        self.driver.execute_script(js)

    @kw_step
    def execute_js(self, step):
        """执行js"""
        self.driver.execute_script(step['data'])

    # 键鼠常用交互: 双击, 右击, 悬停, 拖拽, 回车
    # 报错的原因是需要导入ActionChains类，from selenium.webdriver import ActionChains
    @kw_step
    def double_click(self, step):
        """双击"""
        action = ActionChains(self.driver)
        action.double_click(self.find(step)).perform()

    @kw_step
    def right_click(self, step):
        """右击"""
        action = ActionChains(self.driver)
        action.context_click(self.find(step)).perform()

    @kw_step
    def move_to_element(self, step):
        """悬停"""
        action = ActionChains(self.driver)
        action.move_to_element(self.find(step)).perform()

    @kw_step
    def drag_and_drop(self, step):
        """
        拖拽
        数据step['data']要写成{"by": "xpath", "value": "xxx"}的形式
        """
        source = self.find(step)  # 拿step中需要查找的元素，作为源数据
        # 目标元素数据需要处理
        target_dict = eval(step['data'])
        # 值得注意的是，下方查找元素不能用find()方法，因为find需要传入完整的step步骤数据，我们现在要传入的只有data数据键值对
        target = self.driver.find_element(target_dict['by'], target_dict['value'])
        action = ActionChains(self.driver)
        action.drag_and_drop(source, target).perform()

    @kw_step
    def enter(self, step):
        """回车"""
        # 需要导包Keys包
        self.find(step).send_keys(Keys.ENTER)

    # 文件上传
    @kw_step
    def upload(self, step):
        """
        上传文件(仅支持原生的文件上传操作，如果是其他前端框架则需要用)
        """
        # 需要把相对路径转化为绝对路径
        relative_path = step['data']
        absolute_path = os.path.abspath(relative_path)
        element = self.find(step)
        element.send_keys(absolute_path)

    # frame操作: 切换到某个frame, 切回主文档
    @kw_step
    def switch_to_frame(self, step):
        """
        根据frame元素把焦点切换到某个frame
        我们这里通过定位元素进行切换
        示例：
        # 通过元素把焦点切换到frame中
        el = driver.find_element(By.XPATH, "//iframe[@id='idframe1']")
        driver.switch_to.frame(el)

        """
        element = self.find(step)
        self.driver.switch_to.frame(element)

    @kw_step
    def switch_to_default_content(self, step):
        """把焦点切回主文档"""
        self.driver.switch_to.default_content()
