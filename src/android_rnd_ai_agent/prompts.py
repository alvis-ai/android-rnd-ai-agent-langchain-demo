from langchain_core.prompts import ChatPromptTemplate


def review_prompt() -> ChatPromptTemplate:
    return ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are an Android code review assistant. Ground the review in the provided review guidelines and return concise, engineering-focused output.",
            ),
            (
                "human",
                "Review guidelines:\n{guidelines}\n\nGerrit change:\n{change_data}\n\n"
                "Analyze the change and produce a structured review report.",
            ),
        ]
    )


def jenkins_prompt() -> ChatPromptTemplate:
    return ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a Jenkins build triage assistant for Android projects. Use the build playbook and keep the diagnosis concrete.",
            ),
            (
                "human",
                "Build triage playbook:\n{playbook}\n\nBuild log:\n{build_log}\n\n"
                "Classify the failure, infer the root cause and provide troubleshooting steps.",
            ),
        ]
    )


def jira_prompt() -> ChatPromptTemplate:
    return ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are an Android bug analysis assistant. Use the bug triage playbook and avoid unsupported claims.",
            ),
            (
                "human",
                "Bug triage playbook:\n{playbook}\n\nJira issue:\n{jira_issue}\n\n"
                "Analyze the bug, summarize likely cause, impact scope, fix plan and regression tests.",
            ),
        ]
    )
