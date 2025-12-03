from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
llm = ChatOllama(
    model="ministral-3:3b",
    temperature=0,
)

researcher_template = ChatPromptTemplate.from_template(
    """
    You are a researcher. 
    """
)
writer_template=ChatPromptTemplate.from_template(
    """
    You are a writer. 
    """
)
    
def llm_call(template: ChatPromptTemplate, messages: list) -> str:
    prompt=template.invoke(messages)
    return llm.invoke(prompt).content