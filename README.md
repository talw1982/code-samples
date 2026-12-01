# Code samples

Three short excerpts from the code behind my work on commerce data and AI agents.
Client names, real thresholds and field mappings are left out, so the files do not run on their own.

| File | What it does | Result |
| --- | --- | --- |
| [`update_file_gate.py`](update_file_gate.py) | Before a MERGE import, checks every blank cell against a fresh export of the live store. A blank that would delete a live value fails the file. | On one catalog: 89 valid values saved from a declared deletion. |
| [`hybrid_search.py`](hybrid_search.py) | Knowledge-base search for agent sessions: FTS5 full-text rank plus vector similarity, filtered by client scope. | One client's rules are blocked from another client's work, not mixed in. |
| [`agent_guardrail.py`](agent_guardrail.py) | Checks an agent action before it runs: writes outside the allowed folders need the owner's approval. | A write outside the allowed folders is refused until the owner approves it. |

More work, with numbers and sources: [talweiss.netlify.app](https://talweiss.netlify.app)

Copyright Tal Weiss. All rights reserved. No license is granted to use, copy or modify this code.
