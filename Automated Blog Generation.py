## 📦 Install Required Libraries

!pip install -q langchain langgraph langchain-google-genai google-generativeai tavily-python

## 📚 Import Required Modules

import os
from typing import TypedDict, List

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

from langgraph.graph import StateGraph, END

## 🔑 Set Up Google Gemini API Key

import getpass
os.environ["GOOGLE_API_KEY"] = getpass.getpass("Enter Gemini API Key: ")

## 🤖 Initialize the Gemini Language Model

from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7,
    max_tokens=2048
)

## 🧠 Define the Workflow State

class BlogState(TypedDict):
    topic: str
    outline: str
    research: str
    sections: List[str]
    blog: str

## 📝 Blog Outline Planner Node

planner_prompt = PromptTemplate(
    input_variables=["topic"],
    template="""
You are an expert blog planner.

Create a detailed blog outline for the topic:

Topic: {topic}

Include:
- Introduction
- 4-6 main sections
- Conclusion
"""
)

planner_chain = planner_prompt | llm | StrOutputParser()

def planner_node(state: BlogState):
    outline = planner_chain.invoke({"topic": state["topic"]})
    return {"outline": outline}

## ✍️ Blog Writer Node

writer_prompt = PromptTemplate(
    input_variables=["topic", "outline", "research"],
    template="""
You are a professional blog writer.

Write a high quality blog using:

Topic:
{topic}

Outline:
{outline}

Research:
{research}

Requirements:
- Engaging introduction
- Clear sections with headings
- Informative explanations
- Practical insights
- Strong conclusion
"""
)

writer_chain = writer_prompt | llm | StrOutputParser()

def writer_node(state: BlogState):
    blog = writer_chain.invoke({
        "topic": state["topic"],
        "outline": state["outline"],
        "research": state["research"]
    })
    return {"blog": blog}

## 🔗 Build the LangGraph Workflow

workflow = StateGraph(BlogState)

workflow.add_node("planner", planner_node)
workflow.add_node("researcher", research_node)
workflow.add_node("writer", writer_node)

workflow.set_entry_point("planner")

workflow.add_edge("planner", "researcher")
workflow.add_edge("researcher", "writer")
workflow.add_edge("writer", END)

app = workflow.compile()

## 🚀 Run the Blog Generation Workflow

topic = "Future of Artificial Intelligence in Healthcare"

result = app.invoke({
    "topic": topic,
    "outline": "",
    "research": "",
    "sections": [],
    "blog": ""
})

print(result["blog"])