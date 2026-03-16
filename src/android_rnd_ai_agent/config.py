from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass
class GerritConfig:
    base_url: str
    username: str
    password: str


@dataclass
class JenkinsConfig:
    base_url: str
    username: str
    token: str


@dataclass
class JiraConfig:
    base_url: str
    username: str
    token: str


def _require_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise ValueError(f"Missing required environment variable: {name}")
    return value


def load_gerrit_config() -> GerritConfig:
    return GerritConfig(
        base_url=_require_env("GERRIT_BASE_URL"),
        username=_require_env("GERRIT_USERNAME"),
        password=_require_env("GERRIT_PASSWORD"),
    )


def load_jenkins_config() -> JenkinsConfig:
    return JenkinsConfig(
        base_url=_require_env("JENKINS_BASE_URL"),
        username=_require_env("JENKINS_USERNAME"),
        token=_require_env("JENKINS_TOKEN"),
    )


def load_jira_config() -> JiraConfig:
    return JiraConfig(
        base_url=_require_env("JIRA_BASE_URL"),
        username=_require_env("JIRA_USERNAME"),
        token=_require_env("JIRA_TOKEN"),
    )
