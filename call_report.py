from token_usage import calculate_usage, calculate_cost
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

messages = [
    HumanMessage(content="构建1025通过了吗？"),
    AIMessage(
        content="我来查询构建1025的日志。",
        usage_metadata={
            "input_tokens": 388,
            "output_tokens": 76,
            "total_tokens": 464,
        },
    ),
    ToolMessage(
        content="1: Build completed\n2: exit code 0",
        tool_call_id="T1",
    ),
    AIMessage(
        content="构建1025已通过。",
        usage_metadata={
            "input_tokens": 489,
            "output_tokens": 187,
            "total_tokens": 676,
        },
    ),
]


def build_call_report(messages: list) -> dict:
    result = {
        "model_call_count": 0,
        "tool_call_count": 0,
        "token_usages": [],
    }
    for item in messages:
        if item.type == "tool":
            result["tool_call_count"] += 1
        if item.type == "ai":
            result["model_call_count"] += 1
            usage = item.usage_metadata
            detail = usage.get("input_token_details") or {}
            new_usage = {**usage, "cache_hit_tokens": detail.get("cache_read")}
            result["token_usages"].append(new_usage)
    result["usage"] = calculate_usage(result["token_usages"])
    result["cost"] = calculate_cost(result["usage"])
    return result


def print_call_report(report: dict) -> None:
    usage = report["usage"]
    cost = report.get("cost")
    duration = report.get("duration")
    cache_hit_text = (
        "未知" if usage["cache_hit_tokens"] is None else str(usage["cache_hit_tokens"])
    )
    price_text = "未知" if cost is None else f"¥{cost['total_cost']:.8f}"
    duration_text = "未知" if duration is None else f"{duration:.3f} 秒"
    print(f"""
 ========== Agent 调用报告 ==========
  模型调用次数：{report["model_call_count"]} 次
  工具执行次数：{report["tool_call_count"]} 次
  -----------------------------------
  输入 Token：{usage["input_tokens"]}
  输出 Token：{usage["output_tokens"]}
  总计 Token：{usage["total_tokens"]}
  -----------------------------------
  缓存命中：{cache_hit_text}
  估算费用：{price_text}
  执行耗时：{duration_text}
  ===================================
          """)
    return None


if __name__ == "__main__":
    result = build_call_report(messages)
    print_call_report(result)
