from .orchestrator import Orchestrator

def main(argv=None):
    import sys
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("Usage: python -m app.cli \"<prompt>\"")
        return 2
    prompt = " ".join(argv)
    orch = Orchestrator()
    project_id = "draven-finance" if "finance" in prompt.lower() else "draven-acai"
    print("========================================")
    print("DRAVEN AGENT AI")
    print("========================================\n")
    print("REQUEST\n")
    print(prompt)
    report = orch.submit_request(project_id=project_id, prompt=prompt)
    print("\nPLAN:\n")
    for p in report["plan"]:
        print(f"- {p['title']} (agent={p['agent']}, model={p['model']})")
    print("\nTASK RESULTS:\n")
    for t in report["tasks"]:
        print(f"- {t['task_id']}: status={t['status']} output={t.get('output')} errors={t.get('errors')}")
    print("\nFINAL REPORT:\n")
    print(report)
    print('\nCOST: R$0,00')
    print("========================================")
    return 0

if __name__ == "__main__":
    import sys
    raise SystemExit(main())
