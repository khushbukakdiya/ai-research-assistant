from langchain.agents import initialize_agent, Tool
from langchain.agents.agent_types import AgentType
from langchain_community.llms import Ollama
from app.rag_chain import create_rag_chain


def create_agent():

    rag_chain = create_rag_chain()

    def search_documents(query: str):
        return rag_chain.invoke(query)

    tools = [
        Tool(
            name="Document Search",
            func=search_documents,
            description="Search information from research documents"
        )
    ]

    llm = Ollama(model="llama3")

    agent = initialize_agent(
        tools,
        llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True
    )

    return agent