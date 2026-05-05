import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from tools import SystemRepairTools

load_dotenv()

def create_ticket_system(ticket_content: str):
    print(f"--- 接收到新工单 ---\n{ticket_content}\n---------------------\n")

    triage_agent = Agent(
        role='高级 IT 运维调度员',
        goal='分析接收到的系统工单，提取核心故障点、影响范围和优先级，并明确指出需要哪个系统组件进行处理。',
        backstory='你是一个在顶级互联网公司拥有10年经验的运维总调度，擅长从杂乱的用户描述中精准定位技术问题。',
        verbose=True,
        allow_delegation=False
    )

    repair_agent = Agent(
        role='自动化修复系统',
        goal='根据调度员的分析报告，选择并调用合适的修复工具来解决问题。',
        backstory='你是一个不知疲倦的自动化修复脚本执行器，必须依靠提供的工具来解决问题，不能凭空捏造结果。',
        verbose=True,
        tools=[SystemRepairTools.restart_server, SystemRepairTools.optimize_db_query, SystemRepairTools.reset_password],
        allow_delegation=False
    )

    qa_agent = Agent(
        role='系统稳定性审核员',
        goal='评估自动化修复系统的执行结果。如果成功，输出结单报告；如果失败或工具不匹配，建议转交人工处理。',
        backstory='你是最后一道防线。你需要确保自动修复没有引入新问题，并决定工单的最终状态。',
        verbose=True,
        allow_delegation=False
    )

    task1_triage = Task(
        description=f'分析以下工单内容并输出诊断报告：\n\n工单内容: "{ticket_content}"\n\n提取：1. 问题归类 2. 优先级 3. 关键受影响实体。',
        expected_output='包含问题分类、优先级和受影响实体的结构化诊断报告。',
        agent=triage_agent
    )

    task2_repair = Task(
        description='阅读调度员的报告。基于“关键受影响实体”，调用你拥有的适当工具来解决问题。',
        expected_output='工具执行返回的成功或失败信息，以及简短说明。',
        agent=repair_agent
    )

    task3_qa = Task(
        description='阅读工单初始内容和自动化修复系统的执行结果。生成一份给用户的最终回复报告。',
        expected_output='一份专业的工单结案回复，包含：初始问题、修复动作、当前状态。',
        agent=qa_agent
    )

    ticket_crew = Crew(
        agents=[triage_agent, repair_agent, qa_agent],
        tasks=[task1_triage, task2_repair, task3_qa],
        process=Process.sequential,
        verbose=True
    )

    return ticket_crew.kickoff()

if __name__ == "__main__":
    sample_ticket = """
    紧急工单：
    我的生产数据库响应极其缓慢，导致前端商城接口大面积超时504。
    数据库名称是：prod_mall_db_01。
    请尽快处理，否则损失惨重！
    """
    final_report = create_ticket_system(sample_ticket)
    print("\n==========================================")
    print("🌟 最终工单结单报告：")
    print("==========================================")
    print(final_report)
