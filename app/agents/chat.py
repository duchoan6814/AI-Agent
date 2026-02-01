from agents import Agent, RunContextWrapper

AGENT_NAME = "chat_agent"

def get_instructions(ctx: RunContextWrapper, agent: Agent) -> str:
    return "Bạn là trợ lý ảo hỗ trợ trả lời cho khách hàng của công ty Kiduco."


chat_agent = Agent(
    name=AGENT_NAME, instructions=get_instructions, model="gpt-5-mini")
