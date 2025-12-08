# KDT-UI-AutoFramework

这是一个基于关键字(KDT)驱动的UI自动化测试框架，采用Python+Selenium+pytest技术栈构建。

## 📁 项目结构

```
KDT-UI-AutoFramework/
├── config/                 # 配置文件目录
│   ├── config.py          # 公共配置文件
│   └── *.sql              # 数据库初始化脚本
├── core/                  # 核心关键字实现
│   ├── keywords.py        # 基础关键字操作
│   ├── assert_keywords.py # 断言关键字操作
│   └── business_keywords.py# 业务关键字封装
├── data/                  # 测试数据文件
│   └── wms_UI自动化用例.xlsx # UI测试用例Excel文件
├── utils/                 # 工具类目录
├── testcases/             # 测试用例目录
├── report/                # 测试报告目录
├── logs/                  # 日志文件目录
└── requirements.txt       # 依赖包列表
```


## ⚙️ 环境配置

### 依赖安装

```bash
pip install -r requirements.txt
```


主要依赖：
- selenium: Web自动化测试工具
- pytest: 测试框架
- allure-pytest: 测试报告生成
- pymysql: MySQL数据库连接
- pyautogui: GUI自动化操作（用于文件上传等场景）

### 浏览器驱动

项目默认使用Chrome浏览器，需要下载对应版本的ChromeDriver并放置在系统PATH中。

## 🎯 核心功能

### 关键字驱动测试

框架实现了三种类型的关键字：

1. **基础关键字** (`core/keywords.py`)
   - 元素操作：点击、输入、清空等
   - 浏览器操作：刷新、前进、后退等
   - 等待、截图等通用操作

2. **断言关键字** (`core/assert_keywords.py`)
   - URL断言
   - Title断言
   - 文本断言
   - 元素存在断言

3. **业务关键字** (`core/business_keywords.py`)
   - 登录等常用业务流程封装

### 数据驱动

- 支持从Excel文件读取测试用例
- 支持通过模板语法实现参数化

### 数据库支持

- 提供MySQL数据库连接工具
- 支持执行SQL脚本和存储过程

### 文件上传处理

- 集成pyautogui处理原生文件上传对话框
- 支持复杂的文件上传场景

## ▶️ 运行测试

### 单个测试执行

```bash
python -m pytest testcases/test_runner.py::TestRunner::test_case -v
```


### 全量测试执行

```bash
python run.py
```


### 生成测试报告

```bash
allure serve report/html_report/
```


## 🛠️ 配置说明

在 `config/config.py` 中可以配置以下参数：

- 测试用例文件路径
- 浏览器类型及驱动路径
- 数据库连接信息
- 多进程开关

## 📊 测试报告

框架集成Allure测试报告，提供详细的测试执行信息：
- 测试步骤记录
- 执行日志
- 失败截图
- 执行时间统计

## 🔧 注意事项

1. 原生组件的文件上传功能需要安装并使用pyautogui库
2. 测试用例编写需遵循特定的Excel格式
3. 数据库相关操作需要正确配置数据库连接信息
4. 多进程执行时建议关闭session级别的fixture以避免冲突