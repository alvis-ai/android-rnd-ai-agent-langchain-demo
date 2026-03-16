from __future__ import annotations

import json
import re

from .models import NormalizedGerritInput, NormalizedJenkinsInput, NormalizedJiraInput


def _safe_list(value) -> list:
    if isinstance(value, list):
        return value
    if value is None:
        return []
    return [value]


def normalize_gerrit_change(raw_change: dict) -> NormalizedGerritInput:
    owner = raw_change.get("owner")
    owner_name = ""
    if isinstance(owner, dict):
        owner_name = owner.get("name") or owner.get("username") or owner.get("email") or ""
    elif isinstance(owner, str):
        owner_name = owner

    diff_notes = _safe_list(raw_change.get("diff_notes"))
    labels = []
    raw_labels = raw_change.get("labels", {})
    if isinstance(raw_labels, dict):
        for label_name, label_value in raw_labels.items():
            approved = ""
            if isinstance(label_value, dict):
                approved_info = label_value.get("approved") or {}
                approved = approved_info.get("name") or approved_info.get("username") or ""
            labels.append(f"{label_name}:{approved or 'pending'}")

    return NormalizedGerritInput(
        change_id=raw_change.get("change_id") or raw_change.get("id") or raw_change.get("_number", ""),
        title=raw_change.get("title") or raw_change.get("subject", ""),
        branch=raw_change.get("branch", ""),
        owner=owner_name,
        project=raw_change.get("project", ""),
        status=raw_change.get("status", ""),
        files=_safe_list(raw_change.get("files")),
        summary=raw_change.get("summary") or raw_change.get("commitMessage") or raw_change.get("subject", ""),
        diff_notes=diff_notes,
        labels=labels,
    )


def normalize_jenkins_log(raw_log: str, job_name: str = "sample-job", build_number: str = "sample-build") -> NormalizedJenkinsInput:
    lines = [line.strip() for line in raw_log.splitlines() if line.strip()]
    error_lines = [
        line for line in lines
        if any(token in line.lower() for token in ["error", "failed", "exception", "unresolved reference", "type mismatch"])
    ][:8]

    failed_task = ""
    failure_type = "unknown"
    for line in lines:
        if "task :" in line.lower() and "failed" in line.lower():
            failed_task = line
            failure_type = "gradle_task_failure"
            break
    if not failed_task and any("compilation error" in line.lower() for line in lines):
        failure_type = "compilation_error"

    suspected_modules = sorted(
        {
            match.group(1)
            for line in error_lines
            for match in re.finditer(r"/(app|feature[-_\w]+|core[-_\w]+|lib[-_\w]+)/", line)
        }
    )

    if not suspected_modules and any("payment" in line.lower() for line in error_lines):
        suspected_modules.append("payment")
    if not suspected_modules and any("order" in line.lower() for line in error_lines):
        suspected_modules.append("order")

    troubleshooting_context = lines[-10:]

    return NormalizedJenkinsInput(
        job_name=job_name,
        build_number=build_number,
        failure_type=failure_type,
        failed_task=failed_task,
        error_lines=error_lines,
        suspected_modules=suspected_modules,
        troubleshooting_context=troubleshooting_context,
    )


def normalize_jira_issue(raw_issue: dict) -> NormalizedJiraInput:
    if "fields" in raw_issue:
        fields = raw_issue.get("fields", {})
        versions = [item.get("name", "") for item in fields.get("versions", []) if isinstance(item, dict)]
        logs = []
        description = fields.get("description", "")
        if isinstance(description, dict):
            description = json.dumps(description, ensure_ascii=False)
        return NormalizedJiraInput(
            issue_key=raw_issue.get("key", ""),
            title=fields.get("summary", ""),
            severity=(fields.get("priority") or {}).get("name", ""),
            status=((fields.get("status") or {}).get("name", "")),
            versions=versions,
            module=" / ".join(fields.get("labels", [])[:2]) if fields.get("labels") else "",
            description=description,
            logs=logs,
            related_changes=[],
        )

    versions = []
    raw_version = raw_issue.get("version")
    if raw_version:
        versions.append(str(raw_version))

    return NormalizedJiraInput(
        issue_key=raw_issue.get("issue_key", ""),
        title=raw_issue.get("title", ""),
        severity=raw_issue.get("severity", ""),
        status=raw_issue.get("status", "open"),
        versions=versions,
        module=raw_issue.get("module", ""),
        description=raw_issue.get("description", ""),
        logs=_safe_list(raw_issue.get("logs")),
        related_changes=_safe_list(raw_issue.get("related_changes")),
    )
