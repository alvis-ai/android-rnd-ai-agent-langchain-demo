import argparse

from .workflows import pretty_print_report, run_gerrit_review, run_jenkins_triage, run_jira_analysis


def main() -> None:
    parser = argparse.ArgumentParser(description="Android R&D AI agent demo")
    parser.add_argument(
        "workflow",
        choices=["gerrit", "jenkins", "jira"],
        help="Workflow to run",
    )
    args = parser.parse_args()

    if args.workflow == "gerrit":
        print(pretty_print_report(run_gerrit_review()))
        return

    if args.workflow == "jenkins":
        print(pretty_print_report(run_jenkins_triage()))
        return

    print(pretty_print_report(run_jira_analysis()))
