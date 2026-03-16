from pydantic import BaseModel, Field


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
