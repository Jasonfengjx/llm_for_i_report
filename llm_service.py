import json
import urllib.request
import urllib.error
import os

class LLMRoleOptions:
    MANAGER = "manager"  # 汇报给上级
    TEAM = "team"        # 平级同步
    SELF = "self"        # 个人复盘

class SummaryPeriod:
    DAY = "day"
    WEEK = "week"
    MONTH = "month"

def load_prompt_template(scenario_file: str) -> str:
    """加载存放在 prompts 目录下的提示词模板"""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    prompt_path = os.path.join(base_dir, "prompts", scenario_file)
    with open(prompt_path, "r", encoding="utf-8") as f:
        return f.read()

def get_api_key() -> str:
    """从本地配置文件读取 API Key"""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(base_dir, "config.json")
    try:
        with open(config_path, "r", encoding="utf-8") as f:
            config = json.load(f)
            return config.get("api_key", "")
    except FileNotFoundError:
        return ""

def call_llm(prompt: str) -> str:
    """底层的 LLM 调用封装"""
    url = "https://ark.cn-beijing.volces.com/api/coding/v3/chat/completions"
    api_key = get_api_key()
    
    if not api_key:
        return "错误: 找不到 config.json 或配置中未包含 api_key。请在项目根目录创建 config.json 并配置 API Key。"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    
    data = {
        "model": "deepseek-v3.2",
        "messages": [
            {"role": "system", "content": "你是一个专业的职场沟通助手。"},
            {"role": "user", "content": prompt}
        ]
    }
    
    try:
        req = urllib.request.Request(url, data=json.dumps(data).encode('utf-8'), headers=headers, method='POST')
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode('utf-8'))
            return result['choices'][0]['message']['content']
    except urllib.error.URLError as e:
        return f"调用大模型 API 失败: {e}\n\n请检查网络连接或 API 配置。"
    except Exception as e:
        return f"发生错误: {e}"

def generate_summary_with_llm(tasks: dict, period: str = SummaryPeriod.DAY, role: str = LLMRoleOptions.MANAGER) -> str:
    """
    场景A：基于任务数据的日常工作总结汇报
    """
    template = load_prompt_template("work_report.txt")
    
    done_list = "\n".join([f"- {t['content']} ({t['date']})" for t in tasks.get("done", [])]) or "无记录"
    todo_list = "\n".join([f"- {t['content']} ({t['date']})" for t in tasks.get("todo", [])]) or "无记录"
    
    prompt = template.format(
        period=period,
        role=role,
        done_list=done_list,
        todo_list=todo_list
    )
    return call_llm(prompt)

def process_scenario_with_llm(scenario: str, input_text: str) -> str:
    """
    通用文本处理场景路由器：聊天提炼、会议纪要、技术转业务等
    """
    scenario_files = {
        "chat": "chat_summary.txt",
        "meeting": "meeting_minutes.txt",
        "translate": "tech_to_biz.txt"
    }
    
    file_name = scenario_files.get(scenario)
    if not file_name:
        return "未知的处理场景"
        
    template = load_prompt_template(file_name)
    prompt = template.format(input_text=input_text)
    
    return call_llm(prompt)
