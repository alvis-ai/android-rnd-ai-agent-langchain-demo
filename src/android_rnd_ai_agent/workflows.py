import json
import os

from .knowledge_base import read_markdown
from .models import (
    BugAnalysisReport,
    BuildTriageReport,
    NormalizedGerritInput,
    NormalizedJenkinsInput,
    NormalizedJiraInput,
    ReviewReport,
)


def _build_llm():
    from langchain_openai import ChatOpenAI
    from .prompts import jira_prompt, jenkins_prompt, review_prompt

    model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    temperature = float(os.getenv("OPENAI_TEMPERATURE", "0"))
    llm = ChatOpenAI(model=model, temperature=temperature)
    return llm, review_prompt, jenkins_prompt, jira_prompt


def _resolve_mode(mode: str | None) -> str:
    if mode:
        return mode
    return os.getenv("AI_AGENT_MODE", "mock").strip().lower() or "mock"


def _mock_gerrit_review(change_data: str) -> ReviewReport:
    payload = NormalizedGerritInput.model_validate_json(change_data)
    risk_modules = payload.files[:3]
    findings = []
    recommendations = []

    if any("ViewModel" in item or "viewmodel" in item for item in payload.files):
        findings.append("涉及 ViewModel 状态更新链路，需重点检查 StateFlow / LiveData 状态一致性与空状态处理。")
    if any("Repository" in item or "repository" in item for item in payload.files):
        findings.append("涉及 Repository 层逻辑变更，需检查回调解析、异常兜底和重试逻辑是否影响上层页面状态。")
    if payload.branch.startswith("release/"):
        findings.append("变更发生在 release 分支，需重点关注回归风险、兼容性和日志/开关是否完善。")
    if not findings:
        findings.append("建议重点核查核心业务链路、异常处理和回归影响范围。")

    recommendations.extend(
        [
            "补充支付回调成功/失败、重试和页面返回等路径的回归测试。",
            "确认状态流更新是否覆盖空值、超时和重复回调场景。",
            "为关键链路补充日志和埋点，便于线上问题定位。",
        ]
    )

    return ReviewReport(
        summary=f"该变更主要影响 {payload.title}，风险集中在 {', '.join(risk_modules) if risk_modules else '支付回调和状态刷新链路'}。",
        risk_modules=risk_modules or ["payment", "order"],
        findings=findings,
        recommendations=recommendations,
    )


def _mock_jenkins_triage(build_log: str) -> BuildTriageReport:
    payload = NormalizedJenkinsInput.model_validate_json(build_log)
    root_cause = "构建失败集中在 Kotlin 编译阶段，疑似最近代码重构后引入了未同步的类型或符号引用问题。"
    if payload.error_lines:
        root_cause = f"构建日志显示 {payload.error_lines[0]}，初步判断为 {payload.failure_type}。"

    troubleshooting_steps = [
        "先定位失败任务和首个编译错误，确认是否为最近提交引入。",
        "检查相关类或方法是否重命名、移动或未正确导入。",
        "检查空安全、类型签名和模块依赖是否与当前分支一致。",
    ]
    if payload.suspected_modules:
        troubleshooting_steps.append(f"优先检查模块：{', '.join(payload.suspected_modules)}。")

    fix_suggestions = [
        "修复未解析引用或回滚不完整重构。",
        "补齐缺失 import、类型转换或空值处理逻辑。",
        "在合并前补跑对应模块编译和最小回归用例。",
    ]

    return BuildTriageReport(
        failure_type=payload.failure_type,
        root_cause=root_cause,
        troubleshooting_steps=troubleshooting_steps,
        fix_suggestions=fix_suggestions,
    )


def _mock_jira_analysis(jira_issue: str) -> BugAnalysisReport:
    payload = NormalizedJiraInput.model_validate_json(jira_issue)
    root_cause = "疑似支付成功后的订单状态刷新链路未被稳定触发，导致页面展示仍停留在旧状态。"
    if payload.logs:
        root_cause = f"结合日志信息，问题更可能出现在状态刷新链路：{payload.logs[0]}"

    fix_plan = [
        "检查支付回调成功后是否稳定触发订单详情刷新。",
        "补充状态为空、回调重复、页面重入等边界保护。",
        "将关键状态流转节点增加埋点与错误日志，便于线上追踪。",
    ]
    regression_tests = [
        "覆盖支付失败后重试成功的主流程测试。",
        "覆盖弱网、重复回调和页面重进场景测试。",
        "验证不同版本配置和支付渠道下的订单状态展示一致性。",
    ]

    return BugAnalysisReport(
        root_cause=root_cause,
        impact_scope=f"影响范围主要集中在 {payload.module or '订单支付'} 模块，涉及版本 {', '.join(payload.versions) if payload.versions else '当前提测版本'}。",
        fix_plan=fix_plan,
        regression_tests=regression_tests,
    )


def run_gerrit_review(change_data: str, mode: str | None = None) -> ReviewReport:
    resolved_mode = _resolve_mode(mode)
    if resolved_mode == "mock":
        return _mock_gerrit_review(change_data)

    llm, review_prompt, _, _ = _build_llm()
    chain = review_prompt() | llm.with_structured_output(ReviewReport)
    return chain.invoke(
        {
            "guidelines": read_markdown("android-code-review-guidelines.md"),
            "change_data": change_data,
        }
    )


def run_jenkins_triage(build_log: str, mode: str | None = None) -> BuildTriageReport:
    resolved_mode = _resolve_mode(mode)
    if resolved_mode == "mock":
        return _mock_jenkins_triage(build_log)

    llm, _, jenkins_prompt, _ = _build_llm()
    chain = jenkins_prompt() | llm.with_structured_output(BuildTriageReport)
    return chain.invoke(
        {
            "playbook": read_markdown("jenkins-build-playbook.md"),
            "build_log": build_log,
        }
    )


def run_jira_analysis(jira_issue: str, mode: str | None = None) -> BugAnalysisReport:
    resolved_mode = _resolve_mode(mode)
    if resolved_mode == "mock":
        return _mock_jira_analysis(jira_issue)

    llm, _, _, jira_prompt = _build_llm()
    chain = jira_prompt() | llm.with_structured_output(BugAnalysisReport)
    return chain.invoke(
        {
            "playbook": read_markdown("jira-bug-triage-playbook.md"),
            "jira_issue": jira_issue,
        }
    )


def pretty_print_report(report) -> str:
    if hasattr(report, "model_dump"):
        data = report.model_dump()
    else:
        data = report
    return json.dumps(data, ensure_ascii=False, indent=2)
