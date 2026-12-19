
from typing import TypedDict

from langgraph.graph import StateGraph, START, END

# Import our five AI agents
from agents.research_agent import research_agent
from agents.analysis_agent import analysis_agent
from agents.fact_checker import fact_checker
from agents.writer_agent import writer_agent
from agents.evaluator_agent import evaluator_agent


# Shared State for all agents
class ResearchState(TypedDict):
    topic: str
    paper_format: str
    selected_sections: list
    custom_instructions: str
    university_guidelines: str
    research_data: str
    source_information: str
    sources: list
    analysis_data: str
    fact_check_data: str
    final_report: str
    evaluation: str
   

# Node 1: Research Agent
def research_node(state: ResearchState):
    result = research_agent(state["topic"])

    return {
        "research_data": result["report"],
        "source_information": result["source_information"],
        "sources": result["sources"]
    }

# Node 2: Analysis Agent
def analysis_node(state: ResearchState):
    result = analysis_agent(state["research_data"])

    return {
        "analysis_data": result
    }

# Node 3: Fact-Checking Agent
def fact_check_node(state: ResearchState):
    result = fact_checker(
        state["research_data"],
        state["source_information"]
    )

    return {
        "fact_check_data": result
    }


# Node 4: Writing Agent
def writing_node(state: ResearchState):
    result = writer_agent(
        state["research_data"],
        state["analysis_data"],
        state["fact_check_data"],
        state["paper_format"],
        state["selected_sections"],
        state["custom_instructions"],
        state["university_guidelines"],
        state["sources"]
    )

    return {
        "final_report": result
    }

# Node 5: Quality Evaluation Agent
def evaluation_node(state: ResearchState):
    result = evaluator_agent(
        state["final_report"],
        state["research_data"],
        state["fact_check_data"],
        state["paper_format"],
        state["selected_sections"]
    )

    return {
        "evaluation": result
    }

# Create the LangGraph workflow
workflow = StateGraph(ResearchState)

# Register all five agent nodes
workflow.add_node("research", research_node)
workflow.add_node("analysis", analysis_node)
workflow.add_node("fact_check", fact_check_node)
workflow.add_node("writing", writing_node)
workflow.add_node("evaluation", evaluation_node)


# Define the execution order
workflow.add_edge(START, "research")
workflow.add_edge("research", "analysis")
workflow.add_edge("analysis", "fact_check")
workflow.add_edge("fact_check", "writing")
workflow.add_edge("writing", "evaluation")
workflow.add_edge("evaluation", END)


# Compile the workflow
research_graph = workflow.compile()

