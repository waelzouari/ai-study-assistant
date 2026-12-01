
from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from agents.calculator import calculator_agent
from agents.teacher import teacher_agent
from agents.summarizer import summarizer_agent
from graph.router import choose_agent


class AgentState(TypedDict):
    question: str
    agent: str
    reponse: str


def router_node(state: AgentState):
    agent = choose_agent(state["question"])

    return {"agent": agent}


def calculator_node(state: AgentState):
    reponse = calculator_agent(state["question"])

    return {"reponse": reponse}


def teacher_node(state: AgentState):
    reponse = teacher_agent(state["question"])

    return {"reponse": reponse}


def summarizer_node(state: AgentState):
    reponse = summarizer_agent(state["question"])

    return {"reponse": reponse}


def route_question(state: AgentState):
    return state["agent"]


workflow = StateGraph(AgentState)

workflow.add_node("router", router_node)
workflow.add_node("calculator", calculator_node)
workflow.add_node("teacher", teacher_node)
workflow.add_node("summarizer", summarizer_node)

workflow.add_edge(START, "router")

workflow.add_conditional_edges(
    "router",
    route_question,
    {
        "calculator": "calculator",
        "teacher": "teacher",
        "summarizer": "summarizer"
    }
)

workflow.add_edge("calculator", END)
workflow.add_edge("teacher", END)
workflow.add_edge("summarizer", END)

app = workflow.compile()
