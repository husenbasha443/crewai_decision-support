from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

@CrewBase
class CrewaiDecisionSupport:
    """CrewaiDecisionSupport crew"""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    # -------- AGENTS --------
    @agent
    def market_research_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["agents"]["market_research_agent"],
            verbose=True
        )

    @agent
    def customer_feedback_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["agents"]["customer_feedback_agent"],
            verbose=True
        )

    @agent
    def financial_analysis_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["agents"]["financial_analysis_agent"],
            verbose=True
        )

    @agent
    def risk_assessment_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["agents"]["risk_assessment_agent"],
            verbose=True
        )

    @agent
    def decision_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["agents"]["decision_agent"],
            verbose=True
        )

    # -------- TASKS --------
    @task
    def market_analysis_task(self) -> Task:
        t = self.tasks_config["tasks"]["market_analysis_task"]
        return Task(
            description=t["description"],
            expected_output=t["expected_output"],
            agent=self.market_research_agent()
        )

    @task
    def feedback_analysis_task(self) -> Task:
        t = self.tasks_config["tasks"]["feedback_analysis_task"]
        return Task(
            description=t["description"],
            expected_output=t["expected_output"],
            agent=self.customer_feedback_agent()
        )

    @task
    def financial_evaluation_task(self) -> Task:
        t = self.tasks_config["tasks"]["financial_evaluation_task"]
        return Task(
            description=t["description"],
            expected_output=t["expected_output"],
            agent=self.financial_analysis_agent()
        )

    @task
    def risk_analysis_task(self) -> Task:
        t = self.tasks_config["tasks"]["risk_analysis_task"]
        return Task(
            description=t["description"],
            expected_output=t["expected_output"],
            agent=self.risk_assessment_agent()
        )

    @task
    def final_decision_task(self) -> Task:
        t = self.tasks_config["tasks"]["final_decision_task"]
        return Task(
            description=t["description"],
            expected_output=t["expected_output"],
            agent=self.decision_agent(),
            output_file="blobs/report.md"
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            trace=True
        )
