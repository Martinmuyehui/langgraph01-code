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


def input_node(state: MyState):
    # state就是后期graph创建的字典
    query = state['query']   #从调用graph开始就可以传递初始化的状态，我们就可以给传递query，拿到初始化的query
    return {"query":query} #返回的看着是一个字典，但是实际上后期是把这个字典里面的数据和state字典当中的同名数据进行替换


def web_search_node(state: MyState):
    query = state['query']
    result = f"这个是{query}的网页搜索结果"
    return {"web_search_result":result}

def rag_search_node(state: MyState):
    query = state['query']
    result = f"这个是{query}的rag搜索结果"
    return {"rag_search_result":result}


def finnal_node(state: MyState):
    query = state['query']
    web_search_result = state['web_search_result']
    rag_search_result = state['rag_search_result']
    result = f"这个是{web_search_result}和{rag_search_result}融合后的最终结果"
    return {"finnal_result":result}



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








