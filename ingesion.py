from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from typing import TypedDict

api_key = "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"
llm = ChatOpenAI(api_key = api_key, model = "gpt-4o")

class State(TypedDict):
    topic : str
    rounds : int
    arguments : list

def llm_call(role, prompt):
    response = llm.invoke([
            ("system","you are a professonal debetor"+ role),
            ("user",prompt)        
    ])
    return response.content

def create_dialog(arg_list):
    str1 ="" 
    for arg in arg_list:
        str1 = str1 + arg[0] + " : " + arg[1] + "\n"
    return str1

def debator_pro(s):
    argument = llm_call(f"You are a supporter of topic :{s["topic"]},also counter the opponents argument, give your answerin 2 line",
                         f'This are previous arguments :{create_dialog(s["arguments"])}, Reply this')
    agrs = s["arguments"]
    agrs.append(("pro",argument))
    print("pro :::::",argument)
    return {"arguments" : agrs, "rounds": s["rounds"]+ 1}


def debator_antil(s):
    argument = llm_call(f"You are a opponents of topic :{s["topic"]},also counter the suppoter argument, give your answerin 2 line",
                         f'This are previous arguments :{create_dialog(s["arguments"])}, Reply this')
    agrs = s["arguments"]
    agrs.append(("antil",argument))
    print("pro ::::",argument)
    return {"arguments" : agrs ,"rounds": s["rounds"]+ 1}

graph_debate = StateGraph(State)

def route(s):
    if s["rounds"] > 6:
        return END
    elif s["rounds"]% 2 == 0:
        return "debator_pro"
    else:
        return "debator_antil"

graph_debate.add_node("debator_pro",debator_pro)
graph_debate.add_node("debator_antil",debator_antil)

graph_debate.add_edge(START, "debator_pro")
graph_debate.add_conditional_edges("debator_pro", route)
graph_debate.add_conditional_edges("debator_antil", route)

app = graph_debate.compile()

result = app.invoke({
     "topic" : "will AI take human jobs ",
     "rounds" : 0, 
     "arguments" : []
}
)

