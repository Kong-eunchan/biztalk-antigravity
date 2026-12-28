from dotenv import load_dotenv
from langchain.messages import HumanMessage, SystemMessage
from langchain_upstage import ChatUpstage

from prompts.templates import PROMPTS

load_dotenv()


def convert_tone(text: str, target_audience: str) -> str:
    """수신 대상에 맞는 프롬프트를 적용해 solar-pro4로 말투를 변환합니다."""
    system_prompt = PROMPTS[target_audience]
    llm = ChatUpstage(model="solar-pro4")
    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=text),
    ])
    return str(response.content).strip()
