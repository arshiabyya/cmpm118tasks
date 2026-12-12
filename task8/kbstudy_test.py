# pip install -qU langchain langchain-ollama
from langchain.agents import create_agent
from pyswip import Prolog
prolog = Prolog()
prolog.consult("kbstudy.pl")

#def get_weather(city: str) -> str:
#    """Get weather for a given city."""
#    return f"It's always sunny in {city}!"
def search(question:str) -> str:
    """ return result of search question as string"""
    return open("kbstudy.pl").read()

def run_prolog(query: str) -> str:
    """return result of prolog query as string"""
    try:
        return str(bool(list(prolog.query(query.strip().rstrip(".")))))
    except Exception as e:
        return f"Error: {e}."

agent = create_agent(
    model="ollama:llama3.2",
    tools=[search, run_prolog],
    system_prompt="call search, run_prolog, return query as true/false, trace deduction",
)

result = agent.invoke(
    #{"messages": [{"role": "user", "content": "What's the weather in San Francisco?"}]}
    {"messages": [{"role": "user", "content": "Will steve pass?"}]}
)
print(result["messages"][-1].content_blocks)