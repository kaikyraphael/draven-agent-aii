from .core.types import Task, Project

class PlannerAgent:
    name = "PlannerAgent"

    def plan(self, project: Project, prompt: str):
        goal = prompt.strip()
        tasks = []
        tasks.append(Task(project_id=project.id, title="analisar arquitetura existente", description=f"Analisar o repositório para: {goal}", agent="ResearcherAgent"))
        tasks.append(Task(project_id=project.id, title="criar modelo de cartão", description="Especificar o modelo de dados para cartão", agent="DeveloperAgent"))
        tasks.append(Task(project_id=project.id, title="criar controle de limite", description="Implementar regras de limite para o cartão", agent="DeveloperAgent"))
        tasks.append(Task(project_id=project.id, title="criar controle de fatura", description="Gerar faturas e fluxo de pagamento", agent="DeveloperAgent"))
        tasks.append(Task(project_id=project.id, title="criar testes", description="Adicionar testes unitários e de integração", agent="TesterAgent"))
        tasks.append(Task(project_id=project.id, title="revisar implementação", description="Code review e checklist", agent="ReviewerAgent"))
        return tasks

    def quick_assess(self, prompt: str):
        return f"Planner quick assessment for: {prompt[:60]}"
