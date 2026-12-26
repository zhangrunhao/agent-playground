# agent-playground

用 10 周学习 Agent 开发，目标是独立交付一个**前端构建排障助手**。从一个构建编号出发，查询状态、日志、别名配置和排障手册，区分已知事实、可能原因和下一步。最后用同一批用例比较固定流程和 Agent，判断哪些步骤值得让模型决定。

## 学习计划

**[从这里继续：当前进度和下一次练习](docs/learning-plan/README.md#从这里继续)**。按[陪练方法](docs/ai-learing-method/ai-guided-learning.md)，每次选一项可以验收的改动，自己做第一版、修正并换样本验证。以下是目标版本，不是已实现的功能清单。本地路线在 [Notion 原版](https://app.notion.com/p/427387d074aa80408c53ee3949f8b2d5) 上重构，不会自动同步。

| 周次 | 阶段练习 | 交付目标 |
| --- | --- | --- |
| 第 1 周 | [V0.1 从 Python 函数到第一个 Agent](docs/learning-plan/01-first-agent.md) | 日志助手和调用报告 |
| 第 2–3 周 | [V0.2 手写并调试工具调用循环](docs/learning-plan/02-tool-loop.md) | 有权限、预算和停止条件的循环 |
| 第 4–5 周 | [V0.3 让排障建议有据可查](docs/learning-plan/03-runbooks.md) | 能回查依据的固定流程和 Agent 两版 |
| 第 6–8 周 | [V0.4 交付、评测和修复排障助手](docs/learning-plan/04-delivery-and-evaluation.md) | 可复现的前后端、修复和对照结果 |
| 第 9–10 周 | [V1.0 独立开发、演示与求职](docs/learning-plan/05-portfolio.md) | 独立新需求、演示与岗位证据 |

## 本地验证

使用 Python 3.12 和 uv。在项目根目录按锁文件安装依赖，再运行本地测试，不需要模型密钥：

```bash
uv sync --locked
uv run --locked python test_build_log.py
uv run --locked python test_main.py
uv run --locked python call_report.py
```

[日志测试](test_build_log.py) 会打印工具收到的参数并检查 7 条断言。[天气测试](test_main.py) 打印工具描述并检查模拟天气函数。两者正常退出即通过，导入 [main.py](main.py) 不会触发模型请求。

[调用报告](call_report.py)按 1025 的历史摘录离线回放：2 次模型调用、1 次工具返回、1140 Token。旧样本没有缓存明细和耗时，所以缓存命中、费用和耗时显示「未知」。

## 运行构建排障助手

在项目根目录的 `.env` 中设置 `DEEPSEEK_API_KEY`，不要提交密钥。直接运行会请求 `deepseek:deepseek-flash`，可能产生费用：

```bash
uv run --locked --env-file .env python main.py
```

问题写在 [main.py](main.py) 的 `messages` 中，默认询问构建 1025。仓库自带 1024、1025、1026 三份日志，9999 用于测试找不到记录的情况。

程序先打印 `agent_result`，再显示调用报告。对照 `agent_result["messages"]` 中的模型回复与工具返回，核对调用次数和日志证据。耗时只覆盖 `agent.invoke()`；[费用](token_usage.py)按练习单价估算，不是账单。详见[离线与真实请求的对照记录](docs/learning-plan/records/2026-12-26.md#调用报告核对)。分享终端输出前请移除原始日志、请求标识等敏感内容。

## 下次如何继续

在项目根目录开启支持 `AGENTS.md` 的会话，说「继续学习」或指定阶段。助手按[项目指引](AGENTS.md)核对[总览里的续学入口](docs/learning-plan/README.md#从这里继续)、阶段验收、已有代码和学习记录。旧记录保留当时的安排，当前起点只在总览维护。

每次约 30–45 分钟。完成、到时或疲劳就收尾，记录成果、待复练处和下次起点。阶段验收、已确认新增的练习和备选建议分开记录，见[进度记录方式](docs/learning-plan/README.md#怎样记录进度)。
