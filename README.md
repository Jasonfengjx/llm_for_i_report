# i人职场智能工作总结器 (Work Summarizer)

专为“i人”设计的低阻力碎片化记录与智能汇报工具。通过简单的命令行记录每日的已完成（Done）和待办（Todo），并利用大语言模型（LLM）一键生成高质量的日/周/月报，有效降低职场沟通的心力消耗。

## 功能特性
- **碎片化记录**：随时随地通过命令行记录完成的事项和待办任务。
- **智能汇总**：按照天、周、月的维度，自动提取并整理你在周期内的工作记录。
- **动态润色（已接入大模型）**：接入了火山引擎深求（deepseek-v3.2）模型，根据你的总结受众（上级 manager、平级 team、自己 self），自动生成排版清晰、高专业度的汇报文本。

## 安装与运行
本工具基于 Python 开发，无需安装额外的第三方依赖包。

### 1. 记录已完成的工作 (Done)
```bash
python main.py done "完成了用户登录模块接口设计"
python main.py done "修复了页面偶现崩溃的Bug"
```

### 2. 记录未来的待办 (Todo)
```bash
python main.py todo "明天需要和前端对齐新接口的契约"
```

### 3. 生成智能总结报告 (Report)
使用 `report` 命令，并可以通过参数调整周期和汇报对象。它将自动请求大模型，返回精心润色的汇报文案。
- `--period` 总结周期：可选 `day` (默认), `week`, `month`
- `--role` 汇报对象：可选 `manager` (强调结果与计划,默认), `team` (强调协作), `self` (强调复盘)

**生成今天的日报（对老板汇报）：**
```bash
python main.py report
# 或
python main.py report --period day --role manager
```

**生成本周的周报（给平级团队同步）：**
```bash
python main.py report --period week --role team
```

**生成本月的月度复盘（给自己）：**
```bash
python main.py report --period month --role self
```

## 技术架构与 API
- 数据存储在当前目录的 `tasks.json` 文件中，安全本地化，绝不上传无关数据。
- 大模型接口配置在 [llm_service.py](llm_service.py) 中，目前已默认接入 `deepseek-v3.2` 引擎，开箱即用。
