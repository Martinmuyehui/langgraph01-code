# 一、输入输出数据隔离(过滤)
# from typing import TypedDict
#
# from langgraph.constants import START, END
# from langgraph.graph import StateGraph
#
#
# # 定义一个名为MyState的类型字典，包含三个键：query、rag_search_result、web_search_result和finnal_result
# # 它只是一个结构的定义，目前并没有字典产生
# class MyState(TypedDict):
#     query: str
#     rag_search_result: str
#     web_search_result: str
#     finnal_result: str
#
#
#
# # 这两个结构可以限定过滤输入和输出的state数据
# class InputState(TypedDict):
#     query: str
#
# class OutPutState(TypedDict):
#     finnal_result: str
#
#
#
# def input_node(state: MyState):
#     print(state)
#     # state就是后期graph创建的字典
#     query = state['query']   #从调用graph开始就可以传递初始化的状态，我们就可以给传递query，拿到初始化的query
#     return {"query":query} #返回的看着是一个字典，但是实际上后期是把这个字典里面的数据和state字典当中的同名数据进行替换
#
#
# def web_search_node(state: MyState):
#     query = state['query']
#     result = f"这个是{query}的网页搜索结果"
#     return {"web_search_result":result}
#
# def rag_search_node(state: MyState):
#     query = state['query']
#     result = f"这个是{query}的rag搜索结果"
#     return {"rag_search_result":result}
#
#
# def finnal_node(state: MyState):
#     query = state['query']
#     web_search_result = state['web_search_result']
#     rag_search_result = state['rag_search_result']
#     result = f"这个是{web_search_result}和{rag_search_result}融合后的最终结果"
#     return {"finnal_result":result}
#
#
# # input_schema=InputState,output_schema=OutPutState
# # 这两个参数一旦添加，执行图的时候输入数据就会进行过滤InputState根据这个结构，多余的输入全部排除
# builder = StateGraph(state_schema=MyState,input_schema=InputState,output_schema=OutPutState)
#
# builder.add_node(input_node)
# builder.add_node(web_search_node)
# builder.add_node(rag_search_node)
# builder.add_node(finnal_node)
#
# builder.add_edge(START,"input_node")
# builder.add_edge("input_node","web_search_node")
# builder.add_edge("input_node","rag_search_node")
# builder.add_edge("web_search_node","finnal_node")
# builder.add_edge("rag_search_node","finnal_node")
# builder.add_edge("finnal_node",END)
#
#
# graph = builder.compile()
#
#
# # 执行图
# # 这个字典传递的其实是初始化的state字典
# res = graph.invoke({"query":"你好啊","rag_search_result":"哈哈哈"})
# print(res) #拿的默认是最终的state当中的所有状态字典





# 二、节点间数据隔离
from typing import TypedDict

from langgraph.constants import START, END
from langgraph.graph import StateGraph


# 定义一个名为MyState的类型字典，包含三个键：query、rag_search_result、web_search_result和finnal_result
# 它只是一个结构的定义，目前并没有字典产生
class MyState(TypedDict):
    query: str
    rag_search_result: str
    web_search_result: str
    finnal_result: str



# 下面创建的针对每个节点的结构，只是MyState的子集
class InputState(TypedDict):
    query: str

class WebSearchState(TypedDict):
    query: str
    web_search_result: str

class RagSearchState(TypedDict):
    query: str
    rag_search_result: str

class FinnalState(TypedDict):
    web_search_result: str
    rag_search_result: str
    finnal_result: str


def input_node(state: InputState):
    # state就是后期graph创建的字典
    query = state['query']   #从调用graph开始就可以传递初始化的状态，我们就可以给传递query，拿到初始化的query
    return {"query":query} #返回的看着是一个字典，但是实际上后期是把这个字典里面的数据和state字典当中的同名数据进行替换


def web_search_node(state: WebSearchState):
    query = state['query']
    result = f"这个是{query}的网页搜索结果"
    return {"web_search_result":result}

def rag_search_node(state: RagSearchState):
    query = state['query']
    result = f"这个是{query}的rag搜索结果"
    return {"rag_search_result":result}


def finnal_node(state: FinnalState):
    web_search_result = state['web_search_result']
    rag_search_result = state['rag_search_result']
    result = f"这个是{web_search_result}和{rag_search_result}融合后的最终结果"
    return {"finnal_result":result}


# input_schema=InputState,output_schema=OutPutState
# 这两个参数一旦添加，执行图的时候输入数据就会进行过滤InputState根据这个结构，多余的输入全部排除
builder = StateGraph(state_schema=MyState)

builder.add_node(input_node)
builder.add_node(web_search_node)
builder.add_node(rag_search_node)
builder.add_node(finnal_node)

builder.add_edge(START,"input_node")
builder.add_edge("input_node","web_search_node")
builder.add_edge("input_node","rag_search_node")
builder.add_edge("web_search_node","finnal_node")
builder.add_edge("rag_search_node","finnal_node")
builder.add_edge("finnal_node",END)


graph = builder.compile()


# 执行图
# 这个字典传递的其实是初始化的state字典
res = graph.invoke({"query":"你好啊"})
print(res) #拿的默认是最终的state当中的所有状态字典






