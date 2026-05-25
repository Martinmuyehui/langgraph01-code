from typing import TypedDict

from langchain_core.runnables import RunnableConfig
from langgraph.constants import START, END
from langgraph.graph import StateGraph
from langgraph.runtime import Runtime


# 根据id从数据库查找用户（根据用户是不是VIP用户完善用户问题），判断用户的角色，根据用户角色找大模型进行客服回答


class MyState(TypedDict):
    query: str
    result: str


# 模拟用户表的类
class UserInfo:
    def get_user_by_id(self,user_id):
        return {"id":user_id,"username":"yangmi","age":40,"is_vip":True}


class AgentCreater:
    def get_agent(self):
        from langchain.agents import create_agent
        agent = create_agent(
            model="gpt-4o-mini"
        )
        return agent




def input_node(state: MyState,config: RunnableConfig,runtime: Runtime):
    # 根据用户的id,从数据库当中查找到当前用户
    # 判断当前用户是不是vip,如果是和如果不是，问的问题都需要加上vip或者不是vip用户 问问题
    user_id = config["configurable"]['user_id']
    use_db = runtime.context['user_db']
    user = use_db.get_user_by_id(user_id)
    query = (f"{user['username']}是一个vip用户，年龄是{user['age']},问的问题是{state["query"]}"
             if user['is_vip']
             else f"{user['username']}是一个普通用户，年龄是{user['age']},问的问题是{state["query"]}")

    return {"query":query}


def result_node(state: MyState,config,runtime):
    # 调用大模型回答用户提的问题，最后返回结果
    query = state["query"]
    agent = runtime.context['agent']
    res = agent.invoke(input={"messages":[{"role":"user","content":query}]})
    return {"result":res}






builder = StateGraph(state_schema=MyState)
builder.add_node(input_node)
builder.add_node(result_node)

builder.add_edge(START,"input_node")
builder.add_edge("input_node","result_node")
builder.add_edge("result_node",END)

graph = builder.compile()

res = graph.invoke({"query":"vip用户有什么特权"},
    config={
        "configurable":{
            "user_id":1000
        }
    },
    context={
        "user_db":UserInfo(),
        "agent":AgentCreater().get_agent()
    }

)

print(res)




