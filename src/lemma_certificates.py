"""Build and check the certificate lemmas (L002, L003, ...).

Usage:
    python -m src.lemma_certificates build    regenerate certificates and tables
    python -m src.lemma_certificates check    verify everything (default)

A certificate lemma is a Markdown file in lemmas/ whose tables sit between the
markers  <!-- BEGIN E-TABLE --> ... <!-- END E-TABLE -->  and
<!-- BEGIN K-STEPS --> ... <!-- END K-STEPS --> (and likewise SYMMETRIES), plus a JSON certificate in
lemmas/certificates/.

`check` confirms, for each lemma:
  1. the JSON certificate describes the right configuration of unavoidable.conf;
  2. certificate.verify() accepts it (an independent re-derivation of every line);
  3. the tables printed in the Markdown file are exactly the certificate;
  4. the main checker also finds the configuration D-reducible.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from .certificate import generate, n_lines, render, render_symmetries, verify
from .reducibility import extendable_ids, kempe_orbits, maximal_consistent
from .rsst_format import parse

ROOT = Path(__file__).resolve().parent.parent
LEMMAS = [
    # (lemma id, configuration index, markdown file)
    ("L002", 1, "L002-birkhoff-diamond.md"),
    ("L003", 2, "L003-six-vertex-with-three-fives.md"),
]


def _between(text: str, name: str) -> tuple[int, int]:
    a = text.index(f"<!-- BEGIN {name} -->") + len(f"<!-- BEGIN {name} -->")
    b = text.index(f"<!-- END {name} -->")
    return a, b


def build() -> None:
    cfgs = parse()
    for lemma, idx, md in LEMMAS:
        cert = generate(cfgs[idx - 1])
        assert cert is not None and not verify(cert)
        (ROOT / "lemmas" / "certificates" / f"{lemma}-config-{idx:03d}.json").write_text(
            json.dumps(cert, separators=(",", ":")), encoding="utf-8")
        path = ROOT / "lemmas" / md
        text = path.read_text(encoding="utf-8")
        e_table, k_steps = render(cert)
        for name, body in (("E-TABLE", e_table), ("K-STEPS", k_steps),
                           ("SYMMETRIES", render_symmetries(cert))):
            a, b = _between(text, name)
            text = text[:a] + "\n" + body.rstrip() + "\n" + text[b:]
        path.write_text(text, encoding="utf-8")
        print(f"{lemma}: configuration {idx}, {len(cert['extendable'])} E-lines, "
              f"{len(cert['steps'])} K-steps, {n_lines(cert)} lines")


def check() -> int:
    cfgs = parse()
    ok = True
    for lemma, idx, md in LEMMAS:
        c = cfgs[idx - 1]
        cert = json.loads((ROOT / "lemmas" / "certificates" / f"{lemma}-config-{idx:03d}.json")
                          .read_text(encoding="utf-8"))
        problems = []
        if cert["adj"] != [list(a) for a in c.adj] or cert["ring"] != c.r or cert["n"] != c.n:
            problems.append("certificate is not for this configuration")
        problems += verify(cert)
        text = (ROOT / "lemmas" / md).read_text(encoding="utf-8")
        e_table, k_steps = render(cert)
        for name, body in (("E-TABLE", e_table), ("K-STEPS", k_steps),
                           ("SYMMETRIES", render_symmetries(cert))):
            a, b = _between(text, name)
            if text[a:b].strip() != body.strip():
                problems.append(f"the {name} printed in {md} differs from the certificate")
        if maximal_consistent(c.r, extendable_ids(c.n, c.r, c.adj), kempe_orbits(c.r)).any():
            problems.append("main checker does not find it D-reducible")
        print(f"{lemma} (configuration {idx}): {len(cert['extendable'])} E-lines, "
              f"{len(cert['steps'])} K-steps, {n_lines(cert)} lines:",
              "PASSED" if not problems else problems)
        ok &= not problems
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "build":
        build()
    sys.exit(check())
