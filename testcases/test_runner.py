#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/23 05:12
# @Author : LYH
# @File : test_runner.py
# @IDE : PyCharm
import logging

import pytest
from jinja2 import Template
from core.assert_keywords import AssertKeywords
from core.business_keywords import BusinessKeywords
from core.keywords import Keywords
from utils.allure_utils import allure_init

from utils.excel_utils import read_excel


class TestRunner:
    # 读测试用例文件中的全部数据, 用属性保存即可
    data = read_excel()

    # 不确定后续是否需要提取(暂时注释)
    all = {}

    @pytest.mark.flaky(runs=3, reruns_delay=3)  # 重试,runs表示重试的次数,reruns_delay表示重试的间隔时间; 一般推荐看失败的原因（更直观），注释掉这个便于写测试用例查看效果
    @pytest.mark.parametrize("case", data)
    def test_case(self, case, driver_handler):  # 把测试夹具胶水函数当参数传入，在下方进行调用

        all = self.all

        # 初始化allure报告
        allure_init(case)

        # 测试用例的描述信息日志(python版本小于3.12的内部的双引号得换成单引)
        logging.info(f"用例ID:{case['id']} 模块:{case['feature']} 场景:{case['story']} 标题:{case['title']}")

        # 创建关键字对象
        keywords = Keywords(driver_handler)
        assert_keywords = AssertKeywords(driver_handler)
        business_keywords = BusinessKeywords(driver_handler)

        # 执行每一步
        for step in case["steps"]:
            # 循环遍历查找关键字，如果没找到，则抛出异常
            # for……else……语法:如果循环没有遇到break跳出，则执行else中的代码，如果遇到break跳出，则不执行else中的代码

            # 跟接口自动化不同的是，接口是一条用例一条用例渲染，UI自动化是在步骤中进行渲染,仅需要渲染步骤数据（因为别的位置用不到数据提取）

            step = eval(Template(str(step)).render(all))
            for i in [keywords, assert_keywords, business_keywords]:
                # 使用hasattr判断关键字是否存在, 如果存在则返回True,hasattr作用是判断对象中是否有对应的属性或方法
                if hasattr(i, step["keyword"]):
                    # 匹配关键字: A.__getattribute__(属性名或方法名) -> 返回一个绑定方法对象类型的数据
                    func_name = i.__getattribute__(step["keyword"])  # 可以去kw对象中去找有没有对应的属性或方法

                    # 特殊业务处理，如果是get_attribute(获取元素属性关键字)，则额外保存到all变量中
                    if func_name.__name__ == "get_attribute":
                        key, value = func_name(step)
                        all[key] = value
                        logging.info(f"提取数据成功，此时的all变量为：{all}")
                    # print(func_name)  # 验证返回值类型是否为绑定方法对象类型
                    # print(func_name.__name__)  # 可以通过 绑定方法对象.__name__ 得到方法名
                    func_name(step)

                    break
            else:
                logging.error(f"未找到关键字: {step['keyword']}")
                raise AttributeError(f"❌未找到关键字：{step['keyword']}")


if __name__ == '__main__':
    pytest.main("[-s]")
