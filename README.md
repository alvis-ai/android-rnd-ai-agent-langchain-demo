# Android R&D AI Agent Demo

这是一个基于 `LangChain` 的 Android 研发效能 AI Agent demo，覆盖 3 类典型研发流程：

- `Gerrit Code Review`：分析代码变更、评审风险、输出 review 建议
- `Jenkins Build Triage`：分析构建日志、定位失败原因、生成排查步骤
- `Jira Bug Analysis`：归纳缺陷原因、影响范围和修复建议

项目目标是把简历里提到的 AI 提效能力落成一个可演示的工程样例，而不是单纯的 prompt 示例。

## 项目结构

```text
android-rnd-ai-agent-langchain-demo/
├── .env.example
├── pyproject.toml
├── README.md
├── knowledge/
│   ├── android-code-review-guidelines.md
│   ├── jenkins-build-playbook.md
│   └── jira-bug-triage-playbook.md
├── samples/
│   ├── gerrit_change.json
│   ├── jenkins_failed_build.log
│   └── jira_bug.json
└── src/
    └── android_rnd_ai_agent/
        ├── api_clients.py
        ├── __init__.py
        ├── cli.py
        ├── config.py
        ├── data_sources.py
        ├── knowledge_base.py
        ├── models.py
        ├── normalizers.py
        ├── prompts.py
        └── workflows.py
```

## 核心能力

### 1. Gerrit Code Review Agent

- 读取代码变更、提交说明和评审上下文
- 结合 Android 开发规范和历史风险模式生成 review 建议
- 输出重点风险模块、潜在问题和建议关注点

### 2. Jenkins Build Triage Agent

- 读取构建日志、失败堆栈和任务状态
- 自动判断构建失败类型
- 输出初步原因、排查顺序和建议修复动作

### 3. Jira Bug Analysis Agent

- 读取 Jira 缺陷单、版本信息、日志片段、影响范围
- 自动归纳缺陷成因和相关模块
- 生成修复建议和回归测试建议

## 快速开始

1. 创建虚拟环境并安装依赖

```bash
cd android-rnd-ai-agent-langchain-demo
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

2. 配置环境变量

```bash
cp .env.example .env
```

3. 运行示例

```bash
android-ai-agent gerrit
android-ai-agent jenkins
android-ai-agent jira
```

默认模式为 `mock`，会使用本地规则直接生成演示结果，不依赖真实模型调用。

如果需要切到真实模型：

```bash
android-ai-agent gerrit --mode live
android-ai-agent jenkins --mode live
android-ai-agent jira --mode live
```

4. 使用 API 模式拉取真实系统数据骨架

```bash
android-ai-agent gerrit --source api --change-id I91f1c932demo
android-ai-agent jenkins --source api --job android-release --build 152
android-ai-agent jira --source api --issue AND-2481
```

## 当前实现说明

- 当前 demo 以本地样例数据和本地 Markdown 知识库为基础
- 工作流使用 `LangChain` 的 `ChatPromptTemplate + structured output` 方式组织
- 已预留 Gerrit API、Jenkins API、Jira API 适配层骨架，可进一步扩展为真实工程版本
- 支持 `mock` 与 `live` 两种运行模式，方便本地演示与真实模型切换

## API 适配层

- `config.py`：从环境变量加载 API 配置
- `api_clients.py`：封装 Gerrit、Jenkins、Jira 的基础 HTTP 请求
- `normalizers.py`：将系统原始返回清洗成统一字段结构
- `data_sources.py`：统一管理 `sample` 与 `api` 两种输入来源，并输出标准化后的数据
- `cli.py`：支持在命令行中通过 `--source api` 指定真实系统入口参数

当前 API 模式只提供结构化接入骨架：

- Gerrit：按 `change-id` 读取变更详情
- Jenkins：按 `job + build` 读取构建日志
- Jira：按 `issue key` 读取缺陷单详情

如果 API 未配置，CLI 会直接报错并提示缺失环境变量。

## Mock LLM 模式

为了便于本地演示，项目内置 `mock_llm` 风格的规则化输出模式：

- `mock`：不调用真实模型，直接基于标准化输入和规则模板生成结果
- `live`：调用 LangChain + OpenAI 输出真实分析结果

推荐本地演示顺序：

```bash
android-ai-agent gerrit --mode mock
android-ai-agent jenkins --mode mock
android-ai-agent jira --mode mock
```

## 标准化输出

为避免不同系统返回格式差异影响 Agent 分析，项目会先将原始数据转换成统一结构：

- Gerrit：`change_id / title / branch / owner / files / summary / diff_notes / labels`
- Jenkins：`job_name / build_number / failure_type / error_lines / suspected_modules / troubleshooting_context`
- Jira：`issue_key / title / severity / status / versions / module / description / logs / related_changes`

这样可以让 Prompt、知识库和后续工作流更稳定，也便于后续接入更多平台。

## 可继续扩展

- 接入企业私有知识库和向量检索
- 引入历史 Gerrit 评论和 Jira 工单相似问题检索
- 对接 Jenkins / Jira / Gerrit 实时 API
- 增加 Web 界面或机器人通知能力
