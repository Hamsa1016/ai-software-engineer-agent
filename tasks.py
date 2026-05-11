from crewai import Task
from agents import planner_agent, frontend_agent, backend_agent

planning_task = Task(
    description="Create project architecture",
    agent=planner_agent
)

frontend_task = Task(
    description="Generate React login page",
    agent=frontend_agent
)

backend_task = Task(
    description="Generate Node.js authentication API",
    agent=backend_agent
)