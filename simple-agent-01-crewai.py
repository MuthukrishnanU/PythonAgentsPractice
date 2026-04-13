#pip install crewai python-dotenv

import os
from crewai import Agent, Task, Crew

OPENAI_API_KEY=os.environ.get("OPENAI_API_KEY")

# Define a basic agent
planner = Agent(
    role="Content Planner",
    goal="Plan engaging and factually accurate content on {topic}",
    backstory="""You're working on planning a blog article about {topic}.
    You collect information that helps the audience learn and make decisions.""",
    allow_delegation=False,
    verbose=True
)

# Define the task
plan_task = Task(
    description="Analyze the latest trends in {topic} and create a blog outline.",
    expected_output="A 5-point bulleted outline for a blog post.",
    agent=planner
)

# Assemble the crew and run
my_crew = Crew(
    agents=[planner],
    tasks=[plan_task],
    verbose=True
)

result = my_crew.kickoff(inputs={'topic': 'Artificial Intelligence in 2025'})

print(result)