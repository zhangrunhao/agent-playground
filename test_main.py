from main import get_weather
from langchain_core.utils.function_calling import convert_to_openai_tool

result = convert_to_openai_tool(get_weather)
print(type(result))
print(result)

assert "北京今天是晴天" == get_weather("北京")
