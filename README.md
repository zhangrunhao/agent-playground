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

使用 Python 3.12 和 uv，在项目根目录执行以下命令，不需要模型密钥：

```bash
uv run --locked python test_build_log.py
uv run --locked python -c "from build_log import get_build_log; print(get_build_log(1024))"
```

第一条命令正常退出且无输出，表示 7 条断言通过。第二条会打印带行号的日志：第 2 行是模块解析错误。把 `1024` 换成 `1025` 可查看成功日志，换成 `9999` 会得到 `not_found`。

## 下次如何继续

[2026-12-21 学习记录与下次计划](docs/learning-plan/records/2026-12-21.md)：本地日志工具已通过验证。[main.py](main.py) 还是未完成的天气示例，下次从确认模型服务商、跑通一次工具调用开始。

在阶段页的「独立验收」中勾选已完成的练习，整个阶段通过后再勾选总览中的对应项。

下次在项目根目录开启支持 `AGENTS.md` 的新会话，直接说「继续学习」即可。助手会按[项目指引](AGENTS.md)读取本地总览和第一个未验收的阶段，也可以直接指定阶段。
