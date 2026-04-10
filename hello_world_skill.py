from agno.agent import Agent
from agno.models.openai import OpenAILike
from agno.skills import Skills,LocalSkills
from typing import Iterator
from agno.agent import Agent, RunOutputEvent, RunEvent

agent = Agent(
    model=OpenAILike(
        id="deepseek-ai/DeepSeek-V3.2",
        base_url="https://api.siliconflow.cn/v1",
        api_key="sk-dlxdhtagfkifhmycuxaetbiubgmgzsptkrmhhciqpffpnsti"
        ),
    instructions="Write a report on the topic. Output only the report.",
    markdown=True,
    skills=Skills(loaders=[LocalSkills("./skills")])
)

# Stream the response

agent.print_response(
    "写一段中文",stream=True
)








