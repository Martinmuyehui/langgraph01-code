import operator
from typing import Annotated, Any

from langgraph.checkpoint.memory import InMemorySaver
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
  """
  状态类型定义
  """
  aggregate: Annotated[list, operator.add]

def a(state: State,config):
  print(f'Adding "A" to {state["aggregate"]}')
  return {"aggregate": ["A"]}

def b(state: State,config):
  print(f'Adding "B" to {state["aggregate"]}')
  return {"aggregate": ["B"]}

def b_2(state: State,config):
  print(f'Adding "B_2" to {state["aggregate"]}')
  return {"aggregate": ["B_2"]}

def c(state: State,config):
  print(f'Adding "C" to {state["aggregate"]}')
  return {"aggregate": ["C"]}

def d(state: State,config):
  print(f'Adding "D" to {state["aggregate"]}')
  return {"aggregate": ["D"]}

builder = StateGraph(State)

builder.add_node("a", a)
builder.add_node("b", b)
builder.add_node("b_2", b_2)
builder.add_node("c", c)
builder.add_node("d", d)

builder.add_edge(START, "a")
builder.add_edge("a", "b")
builder.add_edge("a", "c")
builder.add_edge("b", "b_2")
builder.add_edge("b_2", "d")
builder.add_edge("c", "d")
builder.add_edge("d", END)

graph = builder.compile(checkpointer=InMemorySaver())

res = graph.invoke({"aggregate": []},config={
    "configurable":{
        "thread_id":1
    }
})

res1 = graph.invoke({"aggregate": []},config={
    "configurable":{
        "thread_id":1
    }
})

history_state = graph.get_state_history(config={
    "configurable":{
        "thread_id":1
    }
})

# 打印图当中state所有历史状态
print(history_state)
for history in history_state:
    print(history)


# 打印图当中当前状态（最后一步的state状态）
print(graph.get_state(config={
    "configurable":{
        "thread_id":1
    }
}))


