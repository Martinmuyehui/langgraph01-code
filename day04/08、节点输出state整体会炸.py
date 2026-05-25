from typing import TypedDict

from langgraph.constants import START
from langgraph.graph import StateGraph


class MyState(TypedDict):
    query: str
    result: str

def node_1(state):
    state["query"] = "hello"
    state["result"] = "world"
    return state

def node_2(state):
    state["result"] = f"{state['query']} world!"
    state["query"] = f"{state['query']} haha"
    return state


builder = StateGraph(state_schema=MyState)

builder.add_node(node_1)
builder.add_node(node_2)

builder.add_edge(START,"node_1")
builder.add_edge("node_1","node_2")


graph = builder.compile()
res = graph.invoke({"query": "haha"})
print(res)


# 我们在节点当中自己手动去修改state的数据，最终返回整个state,效果是没问题的
# 但是最好不要这么做，因为langgraph底层默认就是拿节点当中返回的字典增量，然后去修改state当中同名键的值
# 如果我们返回整个state,里面增量数据假设很少，但是你还返回了整个state，效率就会低


