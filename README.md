# KDT-UI-AutoFramework

基于关键字驱动（KDT）的 Web UI 自动化测试框架，技术栈为 **Python + Selenium + pytest + Allure**。测试用例写在 Excel 中，每一步用「关键字 + 定位方式 + 元素信息 + 数据」描述，执行时由框架动态分发到对应关键字方法。

## 功能特性

- **关键字驱动**：关键字分为基础操作、断言、业务三类，统一维护在 `core/` 下
- **Excel 用例**：读取工作簿中的全部 Sheet，第二行为字段名，第三行起为用例/步骤数据
- **数据驱动**：步骤文本支持 Jinja2 模板渲染；`get_attribute` 提取的值写入 `all` 变量，供后续步骤引用
- **执行能力**：pytest 参数化、pytest-xdist 多进程、pytest-rerunfailures 失败重试、失败自动截图
- **测试报告**：集成 Allure，记录步骤、日志、截图与耗时
- **数据准备**：通过 MySQL 执行初始化/清理 SQL 与存储过程
- **文件上传**：支持 `input[type=file]` 的 `send_keys` 上传，以及 pyautogui 处理原生文件对话框

## 环境要求

- Python 3.10 及以上
- 浏览器：Chrome 或 Edge
- 浏览器驱动：`DRIVER_TYPE = "local"` 使用本地驱动；`DRIVER_TYPE = "remote"` 时由 webdriver-manager 自动下载
- MySQL（用于测试数据初始化与清理）
- Allure 命令行工具（用于生成/查看报告）

## 快速开始

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 安装 Allure 命令行（任选其一）
npm install -g allure-commandline
# 或从 https://github.com/allure-framework/allure2/releases 下载并加入 PATH

# 3. 修改 config/config.py 中的配置
#    FILE_PATH / BROWSER_TYPE / DRIVER_TYPE / DB_* 等

# 4. 执行全量测试
python run.py

# 5. 打开已生成的 HTML 报告
allure open ./report/html_report
```

也可以直接用 pytest 执行用例文件：

```bash
python -m pytest testcases/test_runner.py -v
```

> `run.py` 会先依次执行 `config/init_warehouse_area.sql`、`config/init_item_type.sql`、`config/destroy.sql`，请确认 `config/config.py` 中的数据库配置指向测试库后再运行。

## 项目结构

```text
kdt-ui-auto-framework/
├── config/
│   ├── config.py                  # 公共配置：用例路径、浏览器、数据库、多进程开关
│   └── *.sql                      # 数据初始化 / 清理脚本
├── core/
│   ├── keywords.py                # 基础关键字
│   ├── assert_keywords.py         # 断言关键字
│   └── business_keywords.py       # 业务关键字
├── data/                          # Excel 测试用例
├── driver/                        # 本地浏览器驱动（按需放置）
├── file/                          # 文件上传用例使用的测试文件
├── log/                           # 运行日志（运行时生成，不入库）
├── report/                        # Allure 结果与 HTML 报告（运行时生成，不入库）
├── testcases/
│   └── test_runner.py             # 参数化执行入口
├── utils/                         # Excel、驱动、数据库、Allure 等工具
├── conftest.py                    # pytest 夹具与失败截图钩子
├── pytest.ini                     # 日志与 pytest 配置
├── run.py                         # 一键执行入口
└── requirements.txt               # Python 依赖
```

## Excel 用例编写说明

- 第 1 行为中文表头，第 2 行为字段名，第 3 行起填写数据
- 工作簿内所有 Sheet 都会读取，用例所属模块由 `feature` 字段决定
- 字段：`id`、`feature`、`story`、`title`、`step_num`、`step_name`、`keyword`、`by`、`value`、`data`、`index`、`is_true`
- 一条用例包含多步时：首行填写 `id`，后续步骤行的 `id` 留空，框架会把这行追加为当前用例的步骤
- `keyword` 对应 `core/` 中已实现的方法名；`by` 使用 Selenium 定位方式（如 `xpath`、`css selector`、`id`）；`value` 为元素信息
- `data` 使用 Python 字面量字符串，例如 `{'username': 'your-user', 'password': 'your-password'}`，请勿写入真实账号
- `is_true` 为真时才会执行该用例

### 关键字一览

- **基础关键字** `core/keywords.py`
  `open`、`click`、`input`、`clear`、`wait`、`shot`、`refresh`、`forward`、`back`、`switch_to_window`、`select_by_text`、`select_by_value`、`accept_alert`、`dismiss_alert`、`scroll_to`、`execute_js`、`double_click`、`right_click`、`move_to_element`、`drag_and_drop`、`enter`、`upload`、`switch_to_frame`、`switch_to_default_content`
- **断言关键字** `core/assert_keywords.py`
  `assert_url`、`assert_title`、`assert_text`、`assert_alert_text`、`assert_element_exist`
- **业务关键字** `core/business_keywords.py`
  `login`、`get_attribute`

> 关键字说明以源码为准，新增关键字后请同步更新本节。

## 配置说明（config/config.py）

| 配置项 | 说明 |
| --- | --- |
| `FILE_PATH` | Excel 用例文件路径，默认 `./data/wms_UI自动化用例.xlsx` |
| `BROWSER_TYPE` | 浏览器类型：`chrome` / `edge` |
| `DRIVER_TYPE` | `local` 使用本地驱动；`remote` 由 webdriver-manager 自动下载 |
| `CHROME_DRIVER_PATH` / `EDGE_DRIVER_PATH` | 本地驱动路径 |
| `HEADLESS` | 是否开启无头模式 |
| `DB_HOST` / `DB_PORT` / `DB_NAME` / `DB_USER` / `DB_PASSWORD` | MySQL 连接配置，仓库中为占位符，请本地填写 |
| `MULTI_PROCESS` | 是否开启多进程；调试时建议关闭 |

## 测试报告

- 中间结果：`report/json_report/`
- HTML 报告：`report/html_report/index.html`
- 日志：`log/test.log`

## 注意事项

1. 原生文件上传对话框需要 pyautogui 支持，运行时请保持桌面会话可用
2. Excel 用例需要严格遵循上述列结构
3. 数据库相关操作前请确认连接信息指向测试环境
4. 多进程执行时建议关闭 session 级 fixture，避免数据初始化冲突
5. 仓库只保存占位配置，请勿提交真实的数据库密码、账号或其他凭据

## 开发规范

- **提交规范**：采用 Conventional Commits，格式为 `<type>(<scope>): <描述>`，详见 [CONTRIBUTING.md](CONTRIBUTING.md)
- **分支管理**：`master` 为主分支并保持可运行；功能、修复、文档分别使用 `feature/*`、`fix/*`、`docs/*` 短生命周期分支，通过 Pull Request 合并
- **发布**：使用语义化版本标签 `vX.Y.Z`

## 仓库地址

- Gitee: <https://gitee.com/lyh53/kdt-ui-auto-framework>
