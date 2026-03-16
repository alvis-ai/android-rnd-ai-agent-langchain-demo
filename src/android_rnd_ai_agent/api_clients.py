from __future__ import annotations

import base64
import json
from urllib.parse import quote
from urllib.request import Request, urlopen

from .config import GerritConfig, JenkinsConfig, JiraConfig


class BaseJsonClient:
    def __init__(self, base_url: str, auth_header: str | None = None):
        self.base_url = base_url.rstrip("/")
        self.auth_header = auth_header

    def _request_text(self, path: str) -> str:
        request = Request(f"{self.base_url}{path}")
        if self.auth_header:
            request.add_header("Authorization", self.auth_header)
        with urlopen(request) as response:
            return response.read().decode("utf-8")

    def _request_json(self, path: str, strip_prefix: str = "") -> dict:
        text = self._request_text(path)
        if strip_prefix and text.startswith(strip_prefix):
            text = text[len(strip_prefix):]
        return json.loads(text)


def _basic_auth(username: str, secret: str) -> str:
    token = base64.b64encode(f"{username}:{secret}".encode("utf-8")).decode("utf-8")
    return f"Basic {token}"


class GerritClient(BaseJsonClient):
    def __init__(self, config: GerritConfig):
        super().__init__(config.base_url, _basic_auth(config.username, config.password))

    def get_change(self, change_id: str) -> dict:
        encoded = quote(change_id, safe="")
        return self._request_json(
            f"/a/changes/{encoded}/detail?o=CURRENT_REVISION&o=CURRENT_COMMIT&o=DETAILED_LABELS",
            strip_prefix=")]}'\n",
        )


class JenkinsClient(BaseJsonClient):
    def __init__(self, config: JenkinsConfig):
        super().__init__(config.base_url, _basic_auth(config.username, config.token))

    def get_build_log(self, job_name: str, build_number: str) -> str:
        encoded_job = quote(job_name, safe="")
        return self._request_text(f"/job/{encoded_job}/{build_number}/consoleText")


class JiraClient(BaseJsonClient):
    def __init__(self, config: JiraConfig):
        super().__init__(config.base_url, _basic_auth(config.username, config.token))

    def get_issue(self, issue_key: str) -> dict:
        encoded_issue = quote(issue_key, safe="")
        return self._request_json(f"/rest/api/2/issue/{encoded_issue}")
