"""Hybrid search in the knowledge core: excerpt.

Every agent session starts with a search of the company knowledge base.
Each chunk gets one score: SQLite FTS5 (BM25) full-text rank plus vector
cosine similarity, with a small boost for authoritative rule types. A chunk
that belongs to another client's scope is not returned as a result; when it
is relevant, it comes back as a blocked warning instead.

Excerpt from query_alfa_core.py. Not runnable on its own: the embedding,
tokenizer, scope rules and the real weights (W_VEC, W_TEXT, WARN_MIN) are
left out.

Result: one client's rules are blocked from another client's work, not mixed in.
"""

q_vec = compute_embedding(query, title=query)
q_tokens = [t for t in tokenize_multilingual(query) if " " not in t and len(t) >= 2]

bm25_scores = {}
if q_tokens:
    fts_terms = " OR ".join(f'"{t}"' for t in dict.fromkeys(q_tokens[:18]))
    for r in conn.execute(
        "SELECT chunk_id, bm25(chunks_fts) AS rank FROM chunks_fts "
        "WHERE chunks_fts MATCH ? LIMIT 120", (fts_terms,)):
        bm25_scores[int(r["chunk_id"])] = abs(float(r["rank"]))
max_bm25 = max(bm25_scores.values()) if bm25_scores else 1.0

for r in vec_rows:
    cid = int(r["chunk_id"])
    cos = float(np.dot(q_vec, blob_to_vec(r["vector_blob"])))
    bm25_norm = bm25_scores.get(cid, 0.0) / max_bm25
    score = W_VEC * cos + W_TEXT * bm25_norm + PRIORITY.get(r["chunk_type"], 0.0)
    ok, reason = chunk_compatibility(r, profile, blocks, allowed_caps)
    if ok:
        hits.append(record(r, score))
    elif score >= WARN_MIN:
        blocked.append(record(r, score, reason))  # relevant, but another client's rules
