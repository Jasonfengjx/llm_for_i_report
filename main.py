import argparse
from datetime import datetime, timedelta
import sys

from storage import TaskManager
from llm_service import generate_summary_with_llm, process_scenario_with_llm, SummaryPeriod, LLMRoleOptions

def main():
    parser = argparse.ArgumentParser(description="i人职场智能工作总结器 (Work Summarizer)")
    subparsers = parser.add_subparsers(dest="command", help="可用命令")

    # Command: done
    parser_done = subparsers.add_parser("done", help="记录一项已完成的工作与排查链路")
    parser_done.add_argument("content", type=str, help="具体工作内容")

    # Command: todo
    parser_todo = subparsers.add_parser("todo", help="记录一项待办事项")
    parser_todo.add_argument("content", type=str, help="待办内容")

    # Command: report (场景A)
    parser_report = subparsers.add_parser("report", help="[场景A] 生成按周期的工作总结与汇报")
    parser_report.add_argument("--period", choices=["day", "week", "month"], default="day", help="总结周期 (默认: day)")
    parser_report.add_argument("--role", choices=["manager", "team", "self"], default="manager", help="汇报对象 (默认: manager)")

    # Command: chat (场景B)
    parser_chat = subparsers.add_parser("chat", help="[场景B] 一键群聊内容爬楼总结")
    parser_chat.add_argument("content", type=str, help="要总结的群聊文字记录")

    # Command: meeting (场景C)
    parser_meet = subparsers.add_parser("meeting", help="[场景C] 散乱会议纪要一键规整排版")
    parser_meet.add_argument("content", type=str, help="自己的散乱会议速记全文")

    # Command: translate (场景D)
    parser_trans = subparsers.add_parser("translate", help="[场景D] 把技术术语/代码提交变成‘业务人话’")
    parser_trans.add_argument("content", type=str, help="充斥技术黑话的原文")

    args = parser.parse_args()
    
    if args.command is None:
        parser.print_help()
        sys.exit(0)

    manager = TaskManager()

    if args.command == "done":
        task = manager.add_done(args.content)
        print(f"✅ 已记录完成/排查项: {task['content']}")
        
    elif args.command == "todo":
        task = manager.add_todo(args.content)
        print(f"📝 已记录待办事项: {task['content']}")
        
    elif args.command == "report":
        today = datetime.now()
        
        if args.period == "day":
            start_date = today.strftime("%Y-%m-%d")
            end_date = start_date
        elif args.period == "week":
            start_date = (today - timedelta(days=today.weekday())).strftime("%Y-%m-%d") # 周一
            end_date = (today + timedelta(days=6 - today.weekday())).strftime("%Y-%m-%d") # 周日
        elif args.period == "month":
            start_date = today.replace(day=1).strftime("%Y-%m-%d")
            # 简单处理月底
            next_month = today.replace(day=28) + timedelta(days=4)
            end_date = (next_month - timedelta(days=next_month.day)).strftime("%Y-%m-%d")
            
        tasks = manager.get_tasks_by_date_range(start_date, end_date)
        
        print(f"🔍 正在收集 [{start_date}] 至 [{end_date}] 的工作记录...")
        print(f"🤖 正在呼叫 AI 进行 {args.period} 维度总结，汇报对象: {args.role} ...\n")
        
        report_content = generate_summary_with_llm(tasks, period=args.period, role=args.role)
        print(report_content)
        
    elif args.command in ["chat", "meeting", "translate"]:
        scenario_names = {
            "chat": "群聊记录爬楼总结提取",
            "meeting": "会议纪要规整排版",
            "translate": "技术术语向业务说明的翻译"
        }
        print(f"🤖 正在呼叫 AI 处理场景: 【{scenario_names[args.command]}】...\n")
        result = process_scenario_with_llm(args.command, args.content)
        print(result)
        
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
