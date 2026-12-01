"""Update-file gate: excerpt.

Before a MERGE import into a live store, every blank cell in the update file is
checked against a fresh export of the store. A blank that would delete a live
value fails the file, unless that field was declared for deletion. A declared
deletion is checked again: a value that looks valid is not deleted silently.

Excerpt from validate_update_file.py. Not runnable on its own: the file
loaders, the live-store snapshot and the real numeric ranges are left out.

Result on one catalog: 89 valid values saved from a declared deletion.
"""

# Only the first row of an existing product can delete a product field.
deletions = defaultdict(list)
for r in existing_top:
    h = norm(r[HI])
    for i, f in PMC:
        if not norm(r[i] if i < len(r) else None) and live.get(h, {}).get(f):
            deletions[f].append((h, live[h][f]))
unexpected = {f: v for f, v in deletions.items() if f not in allow}
add("Zero deletions in fields not declared in --allow-delete", not unexpected,
    "; ".join(f"{f}:{len(v)}" for f, v in unexpected.items()) or "clean")
for f in allow:
    d = deletions.get(f, [])
    if not d:
        continue
    lo, hi_, label = NUMERIC_RANGE.get(f, (None, None, ""))
    suspicious = []
    if lo is not None:
        for h, v in d:
            n = first_num(v)
            if n is not None and lo <= n <= hi_:
                suspicious.append((h, v))
    add(f"Declared deletion of {f}: does not delete a value that looks valid",
        not suspicious, f"{len(d)} deletions")
