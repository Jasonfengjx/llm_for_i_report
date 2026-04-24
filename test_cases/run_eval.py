import json
import sys
import os
from pprint import pprint

# 将根目录加到路径以便引用 llm_service
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from llm_service import generate_summary_with_llm, process_scenario_with_llm

def run_tests():
    case_file = os.path.join(os.path.dirname(__file__), 'cases.json')
    with open(case_file, "r", encoding="utf-8") as f:
        cases = json.load(f)
    
    print("=" * 80)
    print("🚀 开始执行智能总结器多场景端到端测试 🚀")
    print("=" * 80, "\n")
    
    for i, case in enumerate(cases):
        print(f"============================================================")
        print(f"🔥 测试用例 {case['id']}：{case['title']}")
        print(f"👉 场景：{case['scenario']} | 条件：{case['condition']}")
        print(f"🎯 预期表现：{case['expected_action']}")
        print(f"============================================================")
        
        if case['scenario'] == 'report':
            # 将字典转为符合存储格式的结构
            tasks = {
                "done": [{"content": c, "date": "今日"} for c in case['query']['done']],
                "todo": [{"content": c, "date": "未来"} for c in case['query']['todo']]
            }
            print("\n【📌 原始用户输入 Query】:")
            print("  ✅ 已完成：")
            for d in case['query']['done']: print(f"      - {d}")
            print("  📝 待办：")
            for t in case['query']['todo']: print(f"      - {t}")
            
            result = generate_summary_with_llm(tasks, period="day", role=case['condition'])
        else:
            print(f"\n【📌 原始用户输入 Query】:\n{case['query']}")
            result = process_scenario_with_llm(case['scenario'], case['query'])
            
        print("\n" + "-"*30 + " AI 输出结果开始 " + "-"*30)
        print(result)
        print("-" * 30 + " AI 输出结果结束 " + "-" * 30 + "\n\n")

if __name__ == "__main__":
    run_tests()
