from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

def get_text(reply):
    """Extract plain text from Gemini/LangChain replies."""
    if isinstance(reply.content, list):
        return "".join(
            block["text"]
            for block in reply.content
            if isinstance(block, dict) and block.get("type") == "text"
        )
    return reply.content

question = "Explain what an LLM is in 3 short lines."

personas = {
    "Patient Teacher": "You are a warm, patient teacher. Explain concepts simply in 2-3 sentences.",
    "Strict Educator": "You are a strict educator. Provide concise, formally, precise answers and and point out what students usually get wrong.",
    "Trading Buddy": "You are a witty friend who explains everything using stock market, swing trading, Smart Money Concepts (order blocks, liquidity sweeps, backtesting), and TradingView analogies.",
}

print("=== 3 SYSTEM MESSAGES (temperature=0.7) ===")
llm_creative = get_llm(temperature=0.7)
for name, system_prompt in personas.items():
    reply = llm_creative.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=question),
    ])
    print(f"\n--- {name} ---\n{get_text(reply)}")

print(f"\n=== TEMPERATURE 0 vs 1 (Trading Buddy) ===")
for temp in [0.0, 1.0]:
    llm = get_llm(temperature=temp)
    reply = llm.invoke([
        SystemMessage(content=personas["Trading Buddy"]),
        HumanMessage(content=question),
    ])
    text = "".join(block["text"] for block in reply.content if isinstance(block, dict) and block.get("type") == "text") if isinstance(reply.content, list) else reply.content
    print(f"\n--- {name} | temp={temp} ---\n{text}")