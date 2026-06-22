from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from spec_to_test_crew.test_suite_output import (
    TestSuiteOutput,
    write_revised_test_suite_markdown,
    write_test_suite_markdown,
)
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class SpecToTestCrew():
    """SpecToTestCrew crew"""

    agents: list[BaseAgent]
    tasks: list[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def requirements_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['requirements_analyst'], # type: ignore[index]
            verbose=True
        )

    @agent
    def qa_lead(self) -> Agent:
        return Agent(
            config=self.agents_config['qa_lead'], # type: ignore[index]
            verbose=True
        )

    @agent
    def test_engineer(self) -> Agent:
        return Agent(
            config=self.agents_config['test_engineer'], # type: ignore[index]
            verbose=True
        )

    @agent
    def reviewer(self) -> Agent:
        return Agent(
            config=self.agents_config['reviewer'], # type: ignore[index]
            verbose=True
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def elaborate_story(self) -> Task:
        return Task(
            config=self.tasks_config['task_elaborate_story'], # type: ignore[index]
        )

    @task
    def generate_acceptance_criteria(self) -> Task:
        return Task(
            config=self.tasks_config['task_generate_acceptance_criteria'], # type: ignore[index]
            context=[self.elaborate_story()],
            output_file='acceptance_criteria.md'
        )
    
    @task
    def generate_test_suite(self) -> Task:
        return Task(
            config=self.tasks_config['task_generate_test_cases'], # type: ignore[index]
            context=[self.generate_acceptance_criteria()],
            output_pydantic=TestSuiteOutput,
            callback=write_test_suite_markdown,
        )

    @task
    def review_test_suite(self) -> Task:
        return Task(
            config=self.tasks_config['task_review_test_suite'], # type: ignore[index]
            context=[self.generate_acceptance_criteria(), self.generate_test_suite()],
            output_file='audit_report.md'
        )

    @task
    def revise_test_suite(self) -> Task:
        return Task(
            config=self.tasks_config['task_revise_test_suite'], # type: ignore[index]
            context=[self.generate_acceptance_criteria(), self.generate_test_suite(), self.review_test_suite()],
            output_pydantic=TestSuiteOutput,
            callback=write_revised_test_suite_markdown,
        )

    @crew
    def crew(self) -> Crew:
        """Creates the SpecToTestCrew crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge
        # Add your API spec document here using:
        #   from crewai import Knowledge
        #   api_knowledge = Knowledge(source="knowledge/api_spec.md")
        
        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            output_log_file='crew_execution.log',
            # knowledge_sources=['knowledge'], # Load API spec from knowledge folder
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
