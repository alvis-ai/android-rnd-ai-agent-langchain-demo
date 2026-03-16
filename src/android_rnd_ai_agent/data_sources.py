from __future__ import annotations

import json

from .api_clients import GerritClient, JenkinsClient, JiraClient
from .config import load_gerrit_config, load_jenkins_config, load_jira_config
from .knowledge_base import read_sample


def load_gerrit_input(source: str, change_id: str | None = None) -> str:
    if source == "sample":
        return read_sample("gerrit_change.json")
    if not change_id:
        raise ValueError("API mode requires --change-id.")
    client = GerritClient(load_gerrit_config())
    return json.dumps(client.get_change(change_id), ensure_ascii=False, indent=2)


def load_jenkins_input(source: str, job_name: str | None = None, build_number: str | None = None) -> str:
    if source == "sample":
        return read_sample("jenkins_failed_build.log")
    if not job_name or not build_number:
        raise ValueError("API mode requires --job and --build.")
    client = JenkinsClient(load_jenkins_config())
    return client.get_build_log(job_name, build_number)


def load_jira_input(source: str, issue_key: str | None = None) -> str:
    if source == "sample":
        return read_sample("jira_bug.json")
    if not issue_key:
        raise ValueError("API mode requires --issue.")
    client = JiraClient(load_jira_config())
    return json.dumps(client.get_issue(issue_key), ensure_ascii=False, indent=2)
