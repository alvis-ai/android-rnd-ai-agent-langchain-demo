import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="Android R&D AI agent demo")
    parser.add_argument(
        "workflow",
        choices=["gerrit", "jenkins", "jira"],
        help="Workflow to run",
    )
    parser.add_argument(
        "--source",
        choices=["sample", "api"],
        default="sample",
        help="Use bundled sample data or fetch from external API.",
    )
    parser.add_argument(
        "--mode",
        choices=["mock", "live"],
        default="mock",
        help="Use rule-based mock output or real model inference.",
    )
    parser.add_argument("--change-id", help="Gerrit change id for API mode.")
    parser.add_argument("--job", help="Jenkins job name for API mode.")
    parser.add_argument("--build", help="Jenkins build number for API mode.")
    parser.add_argument("--issue", help="Jira issue key for API mode.")
    args = parser.parse_args()

    from .data_sources import load_gerrit_input, load_jenkins_input, load_jira_input
    from .workflows import pretty_print_report, run_gerrit_review, run_jenkins_triage, run_jira_analysis

    if args.workflow == "gerrit":
        payload = load_gerrit_input(args.source, change_id=args.change_id)
        print(pretty_print_report(run_gerrit_review(payload, mode=args.mode)))
        return

    if args.workflow == "jenkins":
        payload = load_jenkins_input(args.source, job_name=args.job, build_number=args.build)
        print(pretty_print_report(run_jenkins_triage(payload, mode=args.mode)))
        return

    payload = load_jira_input(args.source, issue_key=args.issue)
    print(pretty_print_report(run_jira_analysis(payload, mode=args.mode)))
