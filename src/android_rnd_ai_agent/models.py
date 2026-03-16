from pydantic import BaseModel, Field


class NormalizedGerritInput(BaseModel):
    change_id: str = Field(description="Gerrit change identifier.")
    title: str = Field(description="Change title.")
    branch: str = Field(description="Target branch.")
    owner: str = Field(description="Change owner.")
    project: str = Field(description="Project name.")
    status: str = Field(description="Change status.")
    files: list[str] = Field(description="Changed files.")
    summary: str = Field(description="Short summary of the change.")
    diff_notes: list[str] = Field(description="Relevant diff highlights.")
    labels: list[str] = Field(description="Relevant label summary.")


class NormalizedJenkinsInput(BaseModel):
    job_name: str = Field(description="Jenkins job name.")
    build_number: str = Field(description="Build number.")
    failure_type: str = Field(description="Classified failure type.")
    failed_task: str = Field(description="Detected failed task or build stage.")
    error_lines: list[str] = Field(description="Important error lines extracted from the log.")
    suspected_modules: list[str] = Field(description="Modules or files likely related to the failure.")
    troubleshooting_context: list[str] = Field(description="Short context lines from the build log.")


class NormalizedJiraInput(BaseModel):
    issue_key: str = Field(description="Jira issue key.")
    title: str = Field(description="Issue title.")
    severity: str = Field(description="Severity or priority.")
    status: str = Field(description="Issue status.")
    versions: list[str] = Field(description="Affected versions.")
    module: str = Field(description="Affected module.")
    description: str = Field(description="Issue description.")
    logs: list[str] = Field(description="Relevant log excerpts.")
    related_changes: list[str] = Field(description="Related Gerrit changes or commits.")


class ReviewReport(BaseModel):
    summary: str = Field(description="High-level summary of the code review.")
    risk_modules: list[str] = Field(description="Modules or files that deserve special attention.")
    findings: list[str] = Field(description="Potential issues or review comments.")
    recommendations: list[str] = Field(description="Concrete review suggestions.")


class BuildTriageReport(BaseModel):
    failure_type: str = Field(description="Classified build failure type.")
    root_cause: str = Field(description="Most likely root cause.")
    troubleshooting_steps: list[str] = Field(description="Recommended troubleshooting steps.")
    fix_suggestions: list[str] = Field(description="Suggested fixes.")


class BugAnalysisReport(BaseModel):
    root_cause: str = Field(description="Likely root cause of the bug.")
    impact_scope: str = Field(description="Users, modules or versions affected.")
    fix_plan: list[str] = Field(description="Suggested implementation fixes.")
    regression_tests: list[str] = Field(description="Regression test ideas.")
