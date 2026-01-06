from crewai import Agent, Crew, Task, Process
from agents.core.agent_registry import AGENT_REGISTRY
from agents.core.task_registry import TASK_REGISTRY

execution_manager_agent = Agent(
    role="Execution Manager",
    goal="Supervise execution of stages and ensure tasks complete correctly",
    backstory=(
        "You are a workflow execution manager. "
        "You do not perform domain work yourself. "
        "You supervise other agents."
    ),
    verbose=True
)


class StageExecutor:
    def __init__(self, manager_agent, agent_registry, task_registry):
        self.manager = manager_agent
        self.agent_registry = agent_registry
        self.task_registry = task_registry

    def execute(self, stage: dict, shared_context: dict):
        tasks = []
        agents = []

        for task_def in stage["tasks"]:
            agent = self.agent_registry.get(task_def["agent_id"])
            if not agent:
                raise ValueError(f"Agent {task_def['agent_id']} not found in registry")
            agents.append(agent)

            task = self.task_registry.get(task_def["task_id"])
            if not task:
                raise ValueError(f"Task {task_def['task_id']} not found in registry")
            tasks.append(task)
            
        #print(f"[StageExecutor] Executing stage {stage['stage_id']} with agents {[a.role for a in agents]} and tasks {[t.description for t in tasks]}")
        # Stage-driven execution strategy
        if stage["stage_type"] == "execution":
            crew = Crew(
                agents=agents,
                tasks=tasks,
                process=Process.sequential,
                verbose=True,
                tracing=True
            )

        elif stage["stage_type"] == "control":
            crew = Crew(
                agents=agents,
                tasks=tasks,
                manager_agent=self.manager,
                process=Process.hierarchical,
                verbose=True
            )

        else:
            raise ValueError(f"Unknown stage_type: {stage['stage_type']}")

        crew_output = crew.kickoff(inputs=shared_context)

        # ✅ Extract ONLY the last executed agent's output
        final_task_output = crew_output.tasks_output[-1]
        return final_task_output


class ExecutionManager:
    def __init__(self, manager_agent, agent_registry, task_registry):
        self.stage_executor = StageExecutor(manager_agent, agent_registry, task_registry)

    def execute_stage(self, stage: dict, shared_context: dict):

        result = self.stage_executor.execute(stage, shared_context)

        if stage.get("output_key"):
            shared_context[stage["output_key"]] = result.tasks_output[-1].raw

        return result

    def execute_plan(self, execution_plan: dict, shared_context: dict):
        for stage in execution_plan.get("stages", []):
            self.execute_stage(stage, shared_context)

        print("[ExecutionManager] Workflow completed")
        return shared_context


# ✅ PUBLIC ENTRY POINT (this is what app.py should call)
def run_execution_plan(execution_plan: dict, shared_context: dict) -> dict:
    manager = ExecutionManager(
        execution_manager_agent,
        AGENT_REGISTRY,
        TASK_REGISTRY
    )
    return manager.execute_plan(execution_plan, shared_context)
