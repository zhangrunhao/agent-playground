from langchain.agents import create_agent
from build_log import get_build_log
from call_report import build_call_report, print_call_report
import time


def get_weather(city: str) -> str:
    """获取城市天气, 输入为城市名称, 输出是该城市的天气"""
    return f"{city}今天是晴天"


if __name__ == "__main__":
    system_prompt = """
    * 扮演构建助手;
    * 根据日志分析原因;
    * 引用具体日志行号作为证据;
    * 区分已经确认的事实和可能的原因;
    * 证据不足时不编造结论;
    """
    agent = create_agent(
        model="deepseek:deepseek-flash",
        tools=[get_build_log],
        system_prompt=system_prompt,
    )
    messages = [{"role": "user", "content": "构建1025成功了吗?"}]
    starttime = time.perf_counter()
    agent_result = agent.invoke({"messages": messages})
    endtime = time.perf_counter()
    duration = endtime - starttime
    print(agent_result)
    call_report_result = build_call_report(agent_result["messages"])
    call_report_result["duration"] = duration
    print_call_report(call_report_result)
