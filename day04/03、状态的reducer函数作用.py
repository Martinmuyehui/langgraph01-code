# 案例1  串行
# import operator
# from typing import TypedDict, List, Annotated
#
# from langgraph.constants import START, END
# from langgraph.graph import StateGraph
#
# # def add(s1,s2):
# #     return s1+s2
#
# # reducer函数，每个state状态在定义结构的时候都可以带一个统计函数
# # 如果不带，默认这个状态是覆盖，如果带了，我们就可以指定这个状态后期修改是覆盖还是追加
# class MyState(TypedDict):
#     query: str
#     # result: Annotated[str,add]
#     result: Annotated[str,operator.add]
#
#
#
# def node_1(state: MyState):
#     query = state['query']
#     result = f"这是{query}的第一个处理节点返回的结果"
#     return {"result": result}
#
# def node_2(state: MyState):
#     query = state['query']
#     result = f"这是{query}的第二个处理节点返回的结果"
#     return {"result": result}
#
#
# builder = StateGraph(state_schema=MyState)
#
# builder.add_node(node_1)
# builder.add_node(node_2)
#
# builder.add_edge(START, "node_1")
# builder.add_edge("node_1","node_2")
# builder.add_edge("node_2",END)
#
# graph = builder.compile()
#
# res = graph.invoke({"query":"hello world"})
# print(res)


# 案例2  并行

import operator

from typing import TypedDict, Annotated

from langgraph.constants import START, END
from langgraph.graph import StateGraph


class MyState(TypedDict):
    query: str
    result: Annotated[str,operator.add]

def node_1(state: MyState):
    query = state['query']
    result = f"这是{query}的第一个处理节点返回的结果"
    return {"result": result}


def node_2(state: MyState):
    query = state['query']
    result = f"这是{query}的第二个处理节点返回的结果"
    return {"result": result}


builder = StateGraph(state_schema=MyState)

builder.add_node(node_1)
builder.add_node(node_2)
builder.add_edge(START,"node_1")
builder.add_edge(START,"node_2")
builder.add_edge("node_2",END)
builder.add_edge("node_1",END)


graph = builder.compile()
res = graph.invoke({"query":"你好"})
print(res)












