# Project instructions for Claude

Research project: shrink the computer-checked part of the Four Color Theorem
(RSST, 1996) into general lemmas with human-readable proofs. See `README.md`.

## Rules

- **Nothing counts until it is checked mechanically.** Every lemma in `lemmas/` must
  name the configurations it covers, and code in `src/` must confirm the claim for
  each one. Never report coverage that has not been checked.
- **Two tallies, kept separate** (decided 2026-12-21). *Coverage* counts only
  configurations with a human-readable proof. A configuration settled by an exact
  certificate that only a program can check goes in the *machine-checked only* tally
  in `README.md` and is never added to coverage.
- Keep a clear line between what is **proven and checked**, what is **conjectured**,
  and what is **known from the literature**. Cite sources for literature claims.
- Log every working session in `notes/log.md`, including failures and dead ends.
  A cloud session writes its account in its own note instead; the log entry is
  written when its patch is merged.
- The collaborator has an undergraduate mathematics background. Write proofs at the
  level of a careful graduate text, and define graph-theory terms the first time they
  are used.
- Data in `data/` must say where it came from (a URL and the date it was retrieved).
  Never edit downloaded originals; put derived files next to them.
- Python is the default language for `src/`.
- **No computation on the local machine** (decided 2026-12-15: it has too little
  memory). Searches, surveys and solver runs are written up as briefs in
  `notes/cloud-briefs.md` and run in a cloud session, which never pushes: it gets
  the repository as a git bundle (or, if its prompt gives the address, reads the
  public `main`) and returns `git format-patch` files.
  Patches are applied on a branch and checked before they are merged.
