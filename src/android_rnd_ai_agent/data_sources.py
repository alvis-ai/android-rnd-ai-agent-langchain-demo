from __future__ import annotations

import json

from .api_clients import GerritClient, JenkinsClient, JiraClient
from .config import load_gerrit_config, load_jenkins_config, load_jira_config
from .knowledge_base import read_sample
from .normalizers import normalize_gerrit_change, normalize_jenkins_log, normalize_jira_issue


def load_gerrit_input(source: str, change_id: str | None = None) -> str:
    if source == "sample":
        normalized = normalize_gerrit_change(json.loads(read_sample("gerrit_change.json")))
        return json.dumps(normalized.model_dump(), ensure_ascii=False, indent=2)
    if not change_id:
        raise ValueError("API mode requires --change-id.")
    client = GerritClient(load_gerrit_config())
    normalized = normalize_gerrit_change(client.get_change(change_id))
    return json.dumps(normalized.model_dump(), ensure_ascii=False, indent=2)


def load_jenkins_input(source: str, job_name: str | None = None, build_number: str | None = None) -> str:
    if source == "sample":
        normalized = normalize_jenkins_log(read_sample("jenkins_failed_build.log"))
        return json.dumps(normalized.model_dump(), ensure_ascii=False, indent=2)
    if not job_name or not build_number:
        raise ValueError("API mode requires --job and --build.")
    client = JenkinsClient(load_jenkins_config())
    normalized = normalize_jenkins_log(
        client.get_build_log(job_name, build_number),
        job_name=job_name,
        build_number=build_number,
    )
    return json.dumps(normalized.model_dump(), ensure_ascii=False, indent=2)


def load_jira_input(source: str, issue_key: str | None = None) -> str:
    if source == "sample":
        normalized = normalize_jira_issue(json.loads(read_sample("jira_bug.json")))
        return json.dumps(normalized.model_dump(), ensure_ascii=False, indent=2)
    if not issue_key:
        raise ValueError("API mode requires --issue.")
    client = JiraClient(load_jira_config())
    normalized = normalize_jira_issue(client.get_issue(issue_key))
    return json.dumps(normalized.model_dump(), ensure_ascii=False, indent=2)
