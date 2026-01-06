from crewai.tools import tool

@tool("hello_tool")
def hello_tool(name: str) -> str:
    """Greets a person by name"""
    return f"Hello {name}"



from crewai import Agent, Task, Crew
#from langchain_openai import ChatOpenAI

# llm = ChatOpenAI(
#     model="gpt-4.1-mini",
#     temperature=0
# )

agent = Agent(
    role="Greeter",
    goal="Greet people politely using available tools",
    backstory="You are a friendly assistant who always uses tools to greet users.",
    tools=[hello_tool],
    verbose=True
)

task = Task(
    description="Use the hello_tool to greet Benz",
    agent=agent,
    expected_output="A polite greeting message addressing Benz by name"
)


crew = Crew(
    agents=[agent],
    tasks=[task],
    verbose=True
)

result = crew.kickoff()
print(result)
