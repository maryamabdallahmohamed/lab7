import asyncio
from typing import Dict, Any
from src.ollama_model.llm import llm_call
from langchain_core.prompts import ChatPromptTemplate

# Researcher node
async def researcher(state: Dict[str, Any]) -> Dict[str, Any]:
    researcher_template = ChatPromptTemplate.from_template(
        """
        You are a researcher. You are going to search for information online and return it to the writer.
        The user topic is {topic}
        """
    )
    research_result = llm_call(researcher_template, state)
    state["research_result"] = research_result
    attempts = state.get("attempts", 0) + 1
    state["attempts"] = attempts
    state["needs_more_research"] = attempts < 2
    return state

# Writer node
async def writer(state: Dict[str, Any]) -> Dict[str, Any]:

    writer_template = ChatPromptTemplate.from_template(
        """
        You are a writer. You are going to write a summary based on the research result.
        The user topic is {topic}
        """
    )
    summary = llm_call(writer_template, state)
    state["summary"] = summary
    state["needs_more_research"] = False
    return state