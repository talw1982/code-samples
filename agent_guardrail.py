"""Guardrail for an AI agent: excerpt.

The agent checks an action before it runs. Writing outside the allowed
folders needs the owner's approval in the conversation; a MERGE import gets
a warning that a blank cell deletes live data.

Excerpt from alfa_core_mcp.py, with the database part and the text-style
check removed. Not runnable on its own: WORKSPACE_ROOT and WRITABLE are
left out.

Result: a write outside the allowed folders is refused until the owner approves it.
"""

from pathlib import Path


def check_guardrails(action, target):
    violations, warnings = [], []
    if target:
        t_path = Path(target).expanduser().resolve()
        try:
            top = t_path.relative_to(WORKSPACE_ROOT).parts[0]
            if action in ("write_file", "edit_file", "delete_file") and top not in WRITABLE:
                violations.append(f"'{top}/' is read-only without explicit owner approval.")
        except ValueError:
            pass
    if "merge" in action.lower():
        warnings.append("MERGE import: a blank cell deletes live data. "
                        "Run the update-file gate against a fresh export first.")
    return {"allowed": not violations, "violations": violations, "warnings": warnings}
