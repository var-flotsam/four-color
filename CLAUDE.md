# Project instructions for Claude

Research project: shrink the computer-checked part of the Four Color Theorem
(RSST, 1996) into general lemmas with human-readable proofs. See `README.md`.

## Rules

- **Nothing counts until it is checked mechanically.** Every lemma in `lemmas/` must
  name the configurations it covers, and code in `src/` must confirm the claim for
  each one. Never report coverage that has not been checked.
- Keep a clear line between what is **proven and checked**, what is **conjectured**,
  and what is **known from the literature**. Cite sources for literature claims.
- Log every working session in `notes/log.md`, including failures and dead ends.
- The collaborator has an undergraduate mathematics background. Write proofs at the
  level of a careful graduate text, and define graph-theory terms the first time they
  are used.
- Data in `data/` must say where it came from (a URL and the date it was retrieved).
  Never edit downloaded originals; put derived files next to them.
- Python is the default language for `src/`.
