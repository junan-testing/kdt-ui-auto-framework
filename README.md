# kdt-ui-auto-framework

关键字驱动的 Web UI 自动化框架：用例写在 Excel 里，每一步是「关键字 + 定位方式 + 元素信息 + 数据」，执行时框架按关键字名分发到对应方法。技术栈 Python + Selenium + pytest + Allure。

仓库里带的是 WMS（仓储）系统的用例和数据初始化脚本，框架本身和具体业务是分开的，换项目主要换 Excel 和 `config/`。

## 能做什么

- 关键字分三类，都在 `core/`：基础操作（打开、点击、输入、等待、截图、窗口 / frame 切换、拖拽、JS 执行、文件上传等）、断言（URL、标题、文本、弹窗、元素存在）、业务（登录、取属性值）
- Excel 用例：读工作簿全部 Sheet，第 1 行中文表头，第 2 行字段名，第 3 行起是步骤；一条用例多步时首行填 `id`，后续步骤行 `id` 留空
- 数据传递：步骤文本支持 Jinja2 模板；`get_attribute` 提取的值写进 `all` 变量，后续步骤可引用
- 执行：pytest 参数化、pytest-xdist 多进程、失败重试、失败自动截图
- 报告：Allure，步骤、日志、截图、耗时都记
- 数据准备：跑之前用 MySQL 执行初始化 / 清理 SQL 和存储过程
- 文件上传：`input[type=file]` 直接 `send_keys`，原生文件对话框用 pyautogui 处理

## 快速开始

环境：Python 3.10+、Chrome 或 Edge、MySQL、Allure 命令行。

```bash
pip install -r requirements.txt
npm install -g allure-commandline   # 或从 allure2 releases 下载后加到 PATH
```

改 `config/config.py`：用例路径 `FILE_PATH`（默认 `./data/wms_UI自动化用例.xlsx`）、浏览器 `BROWSER_TYPE`、驱动方式 `DRIVER_TYPE`（`local` 用本地驱动，`remote` 由 webdriver-manager 自动下载）、数据库 `DB_*`（仓库里是占位符）、多进程开关 `MULTI_PROCESS`。

```bash
python run.py
allure open ./report/html_report
```

也可以直接跑 pytest：`python -m pytest testcases/test_runner.py -v`。

注意：`run.py` 开头会依次执行 `config/init_warehouse_area.sql`、`config/init_item_type.sql`、`config/destroy.sql` 三个脚本，确认数据库配置指向测试库再运行。

## Excel 字段速查

字段：`id`、`feature`、`story`、`title`、`step_num`、`step_name`、`keyword`、`by`、`value`、`data`、`index`、`is_true`。

- `keyword` 对应 `core/` 里已实现的方法名，写错了执行时才报错
- `by` 用 Selenium 定位方式（`xpath`、`css selector`、`id` 等），`value` 是元素信息
- `data` 写 Python 字面量字符串，如 `{'username': 'your-user', 'password': 'your-password'}`，别写真实账号
- `is_true` 为真才执行；用例所属模块由 `feature` 决定
- `data/` 里另有一份 `测试用例-all_keywords.xlsx`，把关键字挨个过了一遍，写新用例时可以对照

## 目录

```text
config/     公共配置 + 数据初始化 / 清理 SQL
core/       基础、断言、业务三类关键字
data/       Excel 用例（WMS 用例 + 全关键字示例）
driver/     本地浏览器驱动
file/       上传用例用的测试文件
testcases/  test_runner.py，参数化执行入口
utils/      Excel、驱动、数据库、Allure 等工具
run.py      一键入口（初始化数据 → 跑用例 → 生成报告）
```

`log/`、`report/` 是运行时生成的，不入库。

## 已知限制

- 用例和初始化 SQL 是 WMS 项目的，数据库表结构对不上就跑不通，换项目要重写这部分
- `driver/` 里放了一个约 20MB 的 Windows 版 `chromedriver.exe`，版本和本机 Chrome 对不上时要自己换；非 Windows 环境用不了，建议改 `DRIVER_TYPE = "remote"` 自动下载
- 原生文件上传对话框靠 pyautogui 模拟键鼠，运行时需要可用的桌面会话，无头 / CI 环境里这条路走不通
- Excel 列结构写死，`data` 字段是 Python 字面量字符串，格式写错解析就失败
- 多进程执行时建议关掉 session 级 fixture，避免数据初始化互相冲突；调试时建议先关多进程

## 许可证

仓库暂未添加 LICENSE 文件。在补上之前，默认保留所有权利；想复用代码先开 Issue 问一下。

Gitee 镜像：<https://gitee.com/junan-testing/kdt-ui-auto-framework>
