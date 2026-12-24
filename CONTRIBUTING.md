# 贡献指南

感谢参与 KDT-UI-AutoFramework。本文约定提交信息格式与分支管理方式，提交前请先阅读。

## 提交规范

采用 [Conventional Commits](https://www.conventionalcommits.org/zh-hans/) 格式：

```text
<type>(<scope>): <subject>
```

- `type`：必填，见下表
- `scope`：可选，表示影响范围，例如 `core`、`utils`、`config`、`testcases`、`docs`
- `subject`：简短描述，使用中文、动宾结构、不超过 50 个字符，结尾不加句号
- 一次提交只做一件事；涉及多个不相关改动时拆分为多个提交
- 正文（可选）说明改动原因和影响范围，每行不超过 72 个字符

| type | 含义 |
| --- | --- |
| `feat` | 新增功能、关键字或能力 |
| `fix` | 修复缺陷 |
| `docs` | 文档变更 |
| `refactor` | 重构（不改变外部行为） |
| `perf` | 性能优化 |
| `test` | 新增或调整测试 |
| `style` | 格式调整，不影响逻辑 |
| `build` | 依赖、打包或构建相关 |
| `ci` | CI 配置或脚本 |
| `chore` | 杂项，如清理产物、调整配置模板 |
| `revert` | 回滚提交 |

破坏性变更在 `type` 后加 `!`，并在正文中写明迁移方式，例如：

```text
feat(core)!: 调整 upload 关键字参数格式

BREAKING CHANGE: data 列改为 JSON 对象，不再接受列表。
```

提交示例：

```text
feat(core): 新增按文本选择下拉框关键字
fix(utils): 修复数据库连接异常时未释放的问题
docs: 补充 Excel 用例字段说明
chore: 忽略 report 与 log 生成文件
```

## 分支管理

当前仓库为单分支 `master` 模式，约定如下：

- `master`：主分支，始终保持可运行，能够直接执行框架与用例
- `feature/<简述>`：新功能或新关键字，例如 `feature/upload-keyword`
- `fix/<简述>`：缺陷修复，例如 `fix/login-timeout`
- `docs/<简述>`：文档调整，例如 `docs/readme-cleanup`
- 分支名使用小写字母、数字和短横线

工作流程：

1. 从最新 `master` 切出短生命周期分支
2. 在分支上完成改动并本地验证（至少能成功收集用例）
3. 提交前对照提交规范自查
4. 通过 Gitee Pull Request 合并到 `master`，描述改动内容与验证方式
5. 合并后删除已合并的临时分支

## 发布版本

- 使用语义化版本：`v主版本.次版本.修订号`
- 在 `master` 上打标签，例如 `git tag v1.3.0 && git push origin v1.3.0`

## 代码与文档约定

- Python 代码保持 4 空格缩进，命名清晰，避免在代码中硬编码账号、密码、内网地址
- 本地配置和凭据不要提交到仓库
- 新增或修改关键字时同步更新 README 的关键字列表
- 不提交 `report/`、`log/`、IDE 配置和缓存文件
- 修改 Excel 用例模板时保持列结构兼容，并说明字段变化
