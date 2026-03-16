import json
import os

from langchain_openai import ChatOpenAI

from .knowledge_base import read_markdown, read_sample
from .models import BugAnalysisReport, BuildTriageReport, ReviewReport
from .prompts import jira_prompt, jenkins_prompt, review_prompt


def _build_llm():
    model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    temperature = float(os.getenv("OPENAI_TEMPERATURE", "0"))
    return ChatOpenAI(model=model, temperature=temperature)


def run_gerrit_review() -> ReviewReport:
    chain = review_prompt() | _build_llm().with_structured_output(ReviewReport)
    return chain.invoke(
        {
            "guidelines": read_markdown("android-code-review-guidelines.md"),
            "change_data": read_sample("gerrit_change.json"),
        }
    )


def run_jenkins_triage() -> BuildTriageReport:
    chain = jenkins_prompt() | _build_llm().with_structured_output(BuildTriageReport)
    return chain.invoke(
        {
            "playbook": read_markdown("jenkins-build-playbook.md"),
            "build_log": read_sample("jenkins_failed_build.log"),
        }
    )


def run_jira_analysis() -> BugAnalysisReport:
    chain = jira_prompt() | _build_llm().with_structured_output(BugAnalysisReport)
    return chain.invoke(
        {
            "playbook": read_markdown("jira-bug-triage-playbook.md"),
            "jira_issue": read_sample("jira_bug.json"),
        }
    )


def pretty_print_report(report) -> str:
    if hasattr(report, "model_dump"):
        data = report.model_dump()
    else:
        data = report
    return json.dumps(data, ensure_ascii=False, indent=2)
