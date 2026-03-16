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
        ├── __init__.py
        ├── cli.py
        ├── knowledge_base.py
        ├── models.py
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

## 当前实现说明

- 当前 demo 以本地样例数据和本地 Markdown 知识库为基础
- 工作流使用 `LangChain` 的 `ChatPromptTemplate + structured output` 方式组织
- 可继续扩展为接入 Gerrit API、Jenkins API、Jira API 的真实工程版本

## 可继续扩展

- 接入企业私有知识库和向量检索
- 引入历史 Gerrit 评论和 Jira 工单相似问题检索
- 对接 Jenkins / Jira / Gerrit 实时 API
- 增加 Web 界面或机器人通知能力
