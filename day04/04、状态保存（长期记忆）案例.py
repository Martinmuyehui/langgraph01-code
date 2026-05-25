from typing import TypedDict

from langgraph.constants import START, END
from langgraph.graph import StateGraph


class MyState(TypedDict):
    key1: str
    key2: str
    key3: str


def node_1(state: MyState):
    print("node1运行了")
    return {"key1":"value1"}

def node_2(state: MyState):
    print("node2运行了")
    # raise Exception("error")
    return {"key2":"value2"}

def node_3(state: MyState):
    print("node3运行了")
    return {"key3":"value3"}


import sqlite3
from langgraph.checkpoint.sqlite import SqliteSaver
conn = sqlite3.connect("haha.db",check_same_thread=False)



builder = StateGraph(state_schema=MyState)
builder.add_node(node_1)
builder.add_node(node_2)
builder.add_node(node_3)

builder.add_edge(START,"node_1")
builder.add_edge("node_1","node_2")
builder.add_edge("node_2","node_3")
builder.add_edge("node_3",END)


# 第一次运行结束，因为我们有异常，也有长期记忆，所以它会把第一次运行的状态保存，里面牵扯到你问的问题
# 第二次运行，我们先把异常处理完成，再次运行，此时写了消息反而有问题，从头开始执行，因为有记忆，之前的问题已经被记录了
# 即使你这次问的问题和上次一样，那么也是在问题的后面拼接了这个问题，这个问题相当于是“你好啊你好啊”
# 所以我们在运行第二次的时候，千万不要再去写任何消息，这样的话就是顺着第一次的保存状态继续往下走


graph = builder.compile(checkpointer=SqliteSaver(conn=conn))
res = graph.invoke(None,config={
    "configurable":{
        "thread_id":1
    }
})
print(res)





