from langchain.agents import create_agent


def get_weather(city: str) -> str:
    """获取城市天气, 输入为城市名称, 输出是该城市的天气"""
    return f"{city}今天是晴天"


agent = create_agent(
    model="openai:gpt-6.1-sol", tools=[get_weather], system_prompt="你是天气助手"
)
print(type(agent))
