from crewai import Agent

planner_agent = Agent(
    role="Project Planner",
    goal="Plan software architecture",
    backstory="Expert software architect"
)

frontend_agent = Agent(
    role="Frontend Developer",
    goal="Generate React frontend",
    backstory="Expert React engineer"
)

backend_agent = Agent(
    role="Backend Developer",
    goal="Generate Node.js backend",
    backstory="Expert backend engineer"
)