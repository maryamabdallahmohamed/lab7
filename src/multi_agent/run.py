import asyncio
from src.multi_agent.graph import graph

async def main():
    initial_state = {"topic": "Explain LangGraph multi‑agent architecture"}
    result = await graph.ainvoke(initial_state)
    print("--- Execution Log ---")
    for key, value in result.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    asyncio.run(main())