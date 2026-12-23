# agent-playground

用 10 周学习 Agent 开发，目标是独立交付一个**前端构建排障助手**。从一个构建编号出发，查询状态、日志、别名配置和排障手册，区分已知事实、可能原因和下一步。最后用同一批用例比较固定流程和 Agent，判断哪些步骤值得让模型决定。

## 学习计划

[10 周总览与阶段验收清单](docs/learning-plan/README.md)包含每周任务和学习资料。总览和五个阶段的练习均已从 [Notion](https://app.notion.com/p/427387d074aa80408c53ee3949f8b2d5) 保存到本地，不会自动同步。

| 周次 | 阶段练习 |
| --- | --- |
| 第 1 周 | [阶段一｜用构建日志跑通第一个 Agent](docs/learning-plan/01-first-agent.md) |
| 第 2–3 周 | [阶段二｜手写并调试工具调用循环](docs/learning-plan/02-tool-loop.md) |
| 第 4–5 周 | [阶段三｜接入排障知识库，让回答有据可查](docs/learning-plan/03-runbooks.md) |
| 第 6–8 周 | [阶段四｜部署、观测和评测 Agent 应用](docs/learning-plan/04-delivery-and-evaluation.md) |
| 第 9–10 周 | [阶段五｜准备作品演示、面试与第一批投递](docs/learning-plan/05-portfolio.md) |

## 本地验证

使用 Python 3.12 和 uv。在项目根目录按锁文件安装依赖，再运行本地测试，不需要模型密钥：

```bash
uv sync --locked
uv run --locked python test_build_log.py
uv run --locked python test_main.py
```

[日志测试](test_build_log.py) 会打印工具收到的参数并检查 7 条断言。[天气测试](test_main.py) 打印工具描述并检查模拟天气函数。两者正常退出即通过，导入 [main.py](main.py) 不会触发模型请求。

## 运行构建排障助手

在项目根目录的 `.env` 中设置 `DEEPSEEK_API_KEY`，不要提交密钥。直接运行会请求 `deepseek:deepseek-flash`，可能产生费用：

```bash
uv run --locked --env-file .env python main.py
```

问题写在 [main.py](main.py) 的 `messages` 中，当前默认问 9999。只改用户问题即可测试 1024、1025、9999。查看 `result["messages"]` 中的工具名和实参、匹配的 `ToolMessage` 及最终答复，核对结论是否有对应日志支持。参见 [1025 脱敏调用记录](docs/learning-plan/records/2026-12-23.md)。

## 下次如何继续

[2026-12-23 学习记录与下次计划](docs/learning-plan/records/2026-12-23.md#下次练习)：第一阶段已实测三种构建场景。下次先做 1024 反向检查，验证错误行改变时回答是否跟着改变。

在阶段页的「独立验收」中勾选已完成的练习，整个阶段通过后再勾选总览中的对应项。

下次在项目根目录开启支持 `AGENTS.md` 的新会话，直接说「继续学习」即可。助手会按[项目指引](AGENTS.md)读取本地总览和第一个未验收的阶段，也可以直接指定阶段。
