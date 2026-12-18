"""Exact check of a forced-zero set: the trusted part of brief 7.

Usage:  python -m src.check_exact_z RING CONFIG [FILE...]
        python -m src.check_exact_z selftest RING CONFIG [FILE...]

Without FILE the files of the configuration are looked for in
results/exact_z_r{RING}/ and, if there are none, in .cache/exact_z_r{RING}/
(names: CONFIG.txt, CONFIG.certificate.txt, CONFIG.witness.txt, each also
with .gz). Exit status: 0 everything holds; 1 a file is unreadable or a
condition fails; 2 the vectors pass but the merge counts differ from the row
of results/stage3_merge_survey_r{RING}_zero.csv (a contradiction with a
floating-point verdict: to be reported, not hidden). A column that the row
leaves empty (the survey had no answer) is no verdict and contradicts
nothing: it is named, and the status stays 0.

What is checked. B is the 0/1 matrix of `relation_matrix` in src/counting.py
(rows: the ring colourings `canonical_colorings(RING)`, columns: the
partitions `proper_noncrossing(RING)`, both in the order those functions
give). Ext is the set of ring colourings that extend into the configuration,
N the other colourings. The file states a set Z_0 and gives integer vectors
Y (one entry per colouring) and X (one per partition), each with a
denominator; the rational vectors are y = Y / d_y and x = X / d_x.

  certificate   d_y > 0,  B^T Y = 0 in every column,  Y >= 0 on N,
                Y > 0 on Z_0.
                Then Z_0 is inside Z (L004, Theorem B).
  witness       d_x > 0,  (BX) = 0 on Ext,  (BX) >= 0 on N,
                (BX) > 0 on every colouring of N outside Z_0.
                Then no colouring outside Z_0 is in Z (docstring of
                `outside_zero_attempt` in src/stage3_merge_survey.py).

Both together: Z = Z_0, exactly. If Z_0 is all of N the witness has nothing
to show and is not needed. The checker also requires Z_0 to lie inside N.
The set Z_0 is the one the FILE states, not {Y > 0}: a certificate may be
positive on more of N than it claims, and the witness is checked against the
stated set. (If both pass, Y is 0 on N outside Z_0 and BX is 0 on Z_0; the
checker counts the exceptions and they must come out as none.) Since the
denominators are positive, signs and zeros of y and x are those of Y and X,
so every test is a test on integers.

All arithmetic on the vectors is done with Python integers, which do not
overflow. numpy is used only for B itself (entries 0 and 1) and for lists of
positions; no sum is formed in a numpy type.

Where Ext comes from. Here: `extendable_ids` in src/reducibility.py, run on
the configuration as read from the data file. It is an exact combinatorial
computation (a depth-first search over ring colourings and colourings of the
configuration; integers only, no solver). The survey reads the same set from
.cache/rounds_r{RING}.npz (entry 0 = extends), which was computed by that same
function in `src.stage2_closure`. If the cache file is there, the two are
compared, and a difference is a failure. If it is not there, a line of the
output says that the comparison was not made.

Merge counts. From the exact Z the counts of the survey's `zero` mode are
recomputed by set comparison: a safe merge (listed by `safe_partitions`,
imported from src/stage3_merge_survey.py only when needed) is "outright" if
none of its colourings is in N, "with certificate" if it has colourings in N
and all of them are in Z, and "maximal" if no other merge with certificate
is coarser. "alone" is Z = N.

File format (version 1). ASCII text, one item per line, lines ended by a
line feed (carriage returns before it are ignored, so a Windows checkout
does no harm). A name ending in .gz means the same text compressed with
gzip. Integers are written in decimal without sign for zero and positive
numbers, with a leading "-" for negative ones, no leading zeros, any number
of digits.

    exact-z 1
    ring R
    config INDEX
    colourings M              M = number of rows of B
    partitions P              P = number of columns of B
    z0 K                      K = number of colourings in Z_0
    i_1 i_2 ... i_K           their positions (from 0), increasing, one line
                              (an empty line if K = 0)
    certificate M denominator D
    Y_0                       M lines, one integer each
    ...
    witness P denominator D
    X_0                       P lines, one integer each
    ...
    end

The certificate block, the witness block, or both may be left out, and the
blocks may come from different files: all files given must then state the
same ring, configuration and Z_0, and no block may come twice. The last line
must be "end", so a cut-off file is not accepted.

Hashes. `file_hashes` gives the SHA-256 of the file as stored and of the
text (uncompressed, carriage returns removed). `write_file` writes gzip with
no file name and no time in the header, so that the same vectors give the
same compressed bytes with the same zlib; the hash of the text does not
depend on the compression at all.

For a module that produces vectors:

    write_file(path, ring, config, z0, certificate=None, witness=None)
        z0: positions of the colourings of Z_0; certificate and witness:
        a pair (list of integers, denominator) or None. Returns the hashes.
    common_denominator(values)
        a list of Fractions (or integers) as (integers, denominator).
    default_path(ring, config, part="", folder="results", gz=True)
    check(ring, config, files=None, show=True)
        the verdict as a dict; `ok` is True if Z = Z_0 has been proved.
"""
from __future__ import annotations

import csv
import gzip
import hashlib
import re
import sys
import tempfile
from fractions import Fraction
from math import lcm
from pathlib import Path

import numpy as np

from .counting import proper_noncrossing, relation_matrix
from .reducibility import CACHE, canonical_colorings, extendable_ids
from .rsst_format import parse

RES = Path(__file__).resolve().parent.parent / "results"
INTEGER = re.compile(r"0|-?[1-9][0-9]*")
COUNTED = ("nonextending", "forced_zero", "alone", "safe_merges", "outright", "with_certificate",
           "maximal_with_certificate")

if hasattr(sys, "set_int_max_str_digits"):                    # Python refuses to read integers of more than
    sys.set_int_max_str_digits(0)                             # 4300 digits unless told otherwise


class BadFile(ValueError):
    """A vector file that cannot be read as the format in the module docstring."""


# --------------------------------------------------------------------------
# files
# --------------------------------------------------------------------------

def default_path(ring: int, config: int, part: str = "", folder: str = "results", gz: bool = True) -> Path:
    """Where a file of a configuration belongs. part: "" (both blocks),
    "certificate" or "witness"; folder: "results" or "cache"."""
    base = (RES if folder == "results" else CACHE) / f"exact_z_r{ring}"
    return base / (f"{config}." + (f"{part}." if part else "") + "txt" + (".gz" if gz else ""))


def default_files(ring: int, config: int) -> list:
    """The files of a configuration in results/, or else in .cache/."""
    for folder in ("results", "cache"):
        found = [p for part in ("", "certificate", "witness") for gz in (False, True)
                 if (p := default_path(ring, config, part, folder, gz)).exists()]
        if found:
            return found
    return []


def common_denominator(values) -> tuple:
    """Rational numbers as (list of integers, positive denominator)."""
    values = [Fraction(v) for v in values]
    den = lcm(1, *(v.denominator for v in values))
    return [int(v * den) for v in values], den


def _text(ring, config, z0, certificate, witness) -> str:
    lines = ["exact-z 1", f"ring {ring}", f"config {config}",
             f"colourings {len(canonical_colorings(ring))}", f"partitions {len(proper_noncrossing(ring))}"]
    z0 = sorted(int(i) for i in z0)
    lines += [f"z0 {len(z0)}", " ".join(map(str, z0))]
    for name, block in (("certificate", certificate), ("witness", witness)):
        if block is not None:
            numbers, den = block
            lines.append(f"{name} {len(numbers)} denominator {int(den)}")
            lines += [str(int(v)) for v in numbers]
    return "\n".join(lines + ["end"]) + "\n"


def _write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as f:
        if path.name.endswith(".gz"):
            with gzip.GzipFile(filename="", mode="wb", fileobj=f, mtime=0, compresslevel=9) as g:
                g.write(data)
        else:
            f.write(data)


def write_file(path, ring: int, config: int, z0, certificate=None, witness=None) -> dict:
    """Write one file in the format of the module docstring; returns `file_hashes`.
    Nothing is checked here: that is what `check` is for."""
    path = Path(path)
    _write_bytes(path, _text(ring, config, z0, certificate, witness).encode("ascii"))
    return file_hashes(path)


def _read_bytes(path: Path) -> bytes:
    raw = Path(path).read_bytes()
    if Path(path).name.endswith(".gz"):
        try:
            raw = gzip.decompress(raw)
        except Exception as e:                                # cut off or not gzip at all
            raise BadFile(f"not a complete gzip file ({type(e).__name__}: {e})")
    return raw.replace(b"\r\n", b"\n")


def file_hashes(path) -> dict:
    """SHA-256 of the file as stored and of its text (see the module docstring)."""
    return dict(file_sha256=hashlib.sha256(Path(path).read_bytes()).hexdigest(),
                text_sha256=hashlib.sha256(_read_bytes(path)).hexdigest())


def _integer(word: str, where: str) -> int:
    if not INTEGER.fullmatch(word):
        raise BadFile(f"{where}: not an integer: {word[:30]!r}")
    return int(word)


def read_file(path) -> dict:
    """One file as a dict: ring, config, colourings, partitions, z0 (a list),
    and certificate / witness as (list of integers, denominator) or None.
    Raises BadFile if the file is not exactly in the format."""
    try:
        lines = _read_bytes(path).decode("ascii").split("\n")
    except UnicodeDecodeError:
        raise BadFile("not ASCII text")
    if lines[-1] != "" or len(lines) < 2 or lines[-2] != "end":
        raise BadFile("the last line is not 'end': the file is cut off or not of this format")
    lines = lines[:-2]
    if len(lines) < 7 or lines[0] != "exact-z 1":
        raise BadFile("the first line is not 'exact-z 1' or the header is incomplete")
    out = {}
    for line, name in zip(lines[1:6], ("ring", "config", "colourings", "partitions", "z0")):
        words = line.split(" ")
        if len(words) != 2 or words[0] != name:
            raise BadFile(f"expected '{name} NUMBER', found {line[:40]!r}")
        out[name] = _integer(words[1], name)
    count = out["z0"]
    out["z0"] = [_integer(w, "z0") for w in lines[6].split(" ")] if lines[6] else []
    if len(out["z0"]) != count:
        raise BadFile(f"z0 announces {count} colourings and lists {len(out['z0'])}")
    out["certificate"] = out["witness"] = None
    at = 7
    while at < len(lines):
        words = lines[at].split(" ")
        if len(words) != 4 or words[0] not in ("certificate", "witness") or words[2] != "denominator":
            raise BadFile(f"line {at + 1}: expected the start of a block, found {lines[at][:40]!r}")
        name, length = words[0], _integer(words[1], "length of " + words[0])
        if out[name] is not None:
            raise BadFile(f"two {name} blocks")
        if length < 0 or at + 1 + length > len(lines):
            raise BadFile(f"the {name} block announces {length} numbers and the file has fewer")
        numbers = [_integer(lines[at + 1 + k], f"{name} entry {k}") for k in range(length)]
        out[name] = (numbers, _integer(words[3], f"denominator of the {name}"))
        at += 1 + length
    return out


# --------------------------------------------------------------------------
# the mathematics
# --------------------------------------------------------------------------

def extending(ring: int, config: int) -> list:
    """Ext as a list of True/False over the ring colourings, computed here from
    the configuration (exact; see the module docstring)."""
    c = parse()[config - 1]
    if c.index != config or c.r != ring:
        raise SystemExit(f"configuration {config} has ring size {c.r}, not {ring}")
    inside = set(extendable_ids(c.n, c.r, c.adj))
    return [i in inside for i in range(len(canonical_colorings(ring)))]


def _short(v: int) -> str:
    s = str(v)
    return s if len(s) <= 30 else f"{s[:12]}...{s[-6:]} ({len(s.lstrip('-'))} digits)"


def _first(values, wrong) -> str:
    """'' if no (position, value) pair is wrong, or else the first one and how many."""
    bad = [(i, v) for i, v in values if wrong(v)]
    return f"first at {bad[0][0]}: value {_short(bad[0][1])}; {len(bad)} in all" if bad else ""


def check_certificate(B, ext, z0, numbers, den) -> list:
    """The conditions on a certificate, each as (what, '' or how it fails).
    z0 is a set of positions, `numbers` the integers Y."""
    non = [i for i in range(len(ext)) if not ext[i]]
    if len(numbers) != B.shape[0]:
        return [("certificate: one entry per colouring", f"{len(numbers)} entries for {B.shape[0]} colourings")]
    sums = []
    for j in range(B.shape[1]):                               # Python integers throughout: no overflow
        sums.append((j, sum(numbers[i] for i in np.flatnonzero(B[:, j]).tolist())))
    return [("certificate: denominator > 0", "" if den > 0 else f"denominator {_short(den)}"),
            (f"certificate: B^T y = 0 in all {B.shape[1]} columns", _first(sums, lambda v: v != 0)),
            (f"certificate: y >= 0 on N ({len(non)} colourings)", _first([(i, numbers[i]) for i in non], lambda v: v < 0)),
            (f"certificate: y > 0 on Z_0 ({len(z0)} colourings)",
             _first([(i, numbers[i]) for i in sorted(z0)], lambda v: v <= 0))]


def check_witness(B, ext, z0, numbers, den) -> list:
    """The conditions on a witness, each as (what, '' or how it fails), and
    the number of colourings of Z_0 with (BX) not 0 (for a cross-check)."""
    if len(numbers) != B.shape[1]:
        return [("witness: one entry per partition", f"{len(numbers)} entries for {B.shape[1]} partitions")], None
    bx = [sum(numbers[j] for j in np.flatnonzero(B[i]).tolist()) for i in range(B.shape[0])]
    inside = [(i, bx[i]) for i in range(len(ext)) if ext[i]]
    non = [(i, bx[i]) for i in range(len(ext)) if not ext[i]]
    rest = [(i, v) for i, v in non if i not in z0]
    return [("witness: denominator > 0", "" if den > 0 else f"denominator {_short(den)}"),
            (f"witness: Bx = 0 on Ext ({len(inside)} colourings)", _first(inside, lambda v: v != 0)),
            (f"witness: Bx >= 0 on N ({len(non)} colourings)", _first(non, lambda v: v < 0)),
            (f"witness: Bx > 0 on N outside Z_0 ({len(rest)} colourings)", _first(rest, lambda v: v <= 0))], \
        sum(1 for i, v in non if i in z0 and v != 0)


def merge_counts(ring: int, config: int, ext, z0) -> dict:
    """The counts of the survey's `zero` mode for the set Z = z0, by set
    comparison, as the strings of the csv (keys: `COUNTED`)."""
    from .stage3_merge_survey import safe_partitions          # only here: it brings the survey module with it
    B, taus = relation_matrix(ring), proper_noncrossing(ring)
    non = {i for i in range(len(ext)) if not ext[i]}
    safe = safe_partitions(parse()[config - 1])
    outright, good = [], []
    for j in safe:
        target = set(np.flatnonzero(B[:, j]).tolist()) & non
        if not target:
            outright.append(j)
        elif target <= z0:
            good.append(j)
    block_of = {j: {v: b for b in taus[j] for v in b} for j in good}

    def coarser(k, j):                                        # every block of j lies inside one block of k
        return all(len({block_of[k][v] for v in b}) == 1 for b in taus[j])

    maximal = [j for j in good if not any(k != j and coarser(k, j) for k in good)]
    return dict(nonextending=str(len(non)), forced_zero=str(len(z0)), alone="yes" if z0 == non else "no",
                safe_merges=str(len(safe)), outright=str(len(outright)), with_certificate=str(len(good)),
                maximal_with_certificate=str(len(maximal)))


def survey_row(ring: int, config: int):
    """The row of the configuration in the survey's csv, or None."""
    path = RES / f"stage3_merge_survey_r{ring}_zero.csv"
    if not path.exists():
        return None
    with path.open(newline="") as f:
        rows = [row for row in csv.DictReader(f) if row["index"] == str(config)]
    return rows[0] if rows else None


def check(ring: int, config: int, files=None, show: bool = True) -> dict:
    """Check the files of one configuration. Returns a dict:

    ok           True if Z = Z_0 is proved (certificate passes and, unless
                 Z_0 = N, the witness passes)
    certificate, witness   "passed", "failed", "missing" or "not needed"
    conditions   every condition as (what, '' or how it fails)
    failed       the conditions that fail, as text
    z0_size, nonextending, extending
    files        per file: path, file_sha256, text_sha256
    certificate_denominator, certificate_digits, witness_denominator,
    witness_digits         the denominators and the number of digits of the
                           largest numerator (None without the block)
    counts       the merge counts from Z_0 (only if ok)
    csv          "equal", "differs: ...", "no row", or "no verdict in the
                 row for ...; the other columns equal" (only if ok)
    ext_cache    "equal", "differs" or "absent": Ext against .cache/rounds
    status       the exit status: 0, 1 or 2 (module docstring)"""
    say = print if show else (lambda *a, **k: None)
    files = [Path(p) for p in (files or default_files(ring, config))]
    out = dict(ok=False, certificate="missing", witness="missing", conditions=[], failed=[], files=[], status=1,
               certificate_denominator=None, certificate_digits=None, witness_denominator=None, witness_digits=None)
    cond = out["conditions"]

    def done():
        out["failed"] = [f"{what}: {how}" for what, how in cond if how]
        for what, how in cond:
            say(f"  {what:<58} " + (f"FAILS ({how})" if how else "ok"))
        z_all = "z0_size" in out and out["z0_size"] == out["nonextending"]
        if z_all and out["witness"] == "missing":
            out["witness"] = "not needed"
        out["ok"] = not out["failed"] and out["certificate"] == "passed" and out["witness"] in ("passed", "not needed")
        say(f"  certificate {out['certificate']}, witness {out['witness']}"
            + (" (Z_0 is all of N)" if out["witness"] == "not needed" else ""))
        if not out["ok"]:
            say(f"REJECTED: ring {ring} configuration {config}: Z = Z_0 is not proved by these files")
            return out
        say(f"EXACT: ring {ring} configuration {config}: Z = Z_0, {out['z0_size']} of {out['nonextending']} "
            "non-extending colourings")
        out["counts"] = merge_counts(ring, config, ext, z0)
        row = survey_row(ring, config)
        blank = [k for k in COUNTED if row and row[k] == ""]   # the survey had no answer: nothing to contradict
        differ = [f"{k} {out['counts'][k]} here, {row[k]} in the csv" for k in COUNTED
                  if row and k not in blank and out["counts"][k] != row[k]]
        out["csv"] = "no row" if row is None else "differs: " + "; ".join(differ) if differ else \
            f"no verdict in the row for {', '.join(blank)}; the other columns equal" if blank else "equal"
        out["status"] = 2 if differ else 0
        say("  merge counts from the exact Z: " + ", ".join(f"{k} {out['counts'][k]}" for k in COUNTED))
        say(f"  survey csv (stage3_merge_survey_r{ring}_zero.csv): {out['csv']}"
            + ("   <-- CONTRADICTS THE STORED VERDICT" if differ else ""))
        return out

    say(f"ring {ring} configuration {config}")
    if not files:
        cond.append(("files", "none given and none found"))
        return done()
    B = relation_matrix(ring)
    ext = extending(ring, config)
    out["extending"], out["nonextending"] = sum(ext), len(ext) - sum(ext)
    say(f"  {len(ext)} ring colourings, {B.shape[1]} partitions; Ext {out['extending']}, N {out['nonextending']}")
    stored = CACHE / f"rounds_r{ring}.npz"
    if stored.exists():                                       # what the survey used
        same = [bool(v) for v in (np.load(stored)[str(config)] == 0)] == ext
        cond.append(("Ext computed here = Ext in .cache/rounds", "" if same else "they differ"))
        out["ext_cache"] = "equal" if same else "differs"
    else:
        out["ext_cache"] = "absent"
        say(f"  {stored.name} is not in .cache: Ext is the set computed here, NOT compared with the survey's")
    head, blocks = None, dict(certificate=None, witness=None)
    for path in files:
        try:
            data = read_file(path)
            out["files"].append(dict(path=str(path), **file_hashes(path)))
            say(f"  file {path}  sha256 {out['files'][-1]['file_sha256']}  text {out['files'][-1]['text_sha256']}")
        except (BadFile, OSError) as e:
            cond.append((f"file {path.name} can be read", str(e)))
            return done()
        this = (data["ring"], data["config"], data["colourings"], data["partitions"], data["z0"])
        if (data["ring"], data["config"]) != (ring, config):
            cond.append((f"file {path.name} is for this configuration", f"it says ring {data['ring']} configuration {data['config']}"))
            return done()
        if data["colourings"] != B.shape[0] or data["partitions"] != B.shape[1]:
            cond.append((f"file {path.name} has the sizes of B", f"it says {data['colourings']} x {data['partitions']}"))
            return done()
        if head is not None and this != head:
            cond.append((f"file {path.name} states the same Z_0 as the others", "it does not"))
            return done()
        head = this
        for name in blocks:
            if data[name] is not None and blocks[name] is not None:
                cond.append((f"one {name} only", f"{path.name} brings a second one"))
                return done()
            blocks[name] = blocks[name] or data[name]
    listed = head[4]
    z0 = set(listed)
    out["z0_size"] = len(z0)
    say(f"  claimed Z_0: {len(z0)} colourings")
    cond.append(("Z_0 is listed in increasing order, without repeats",
                 "" if all(a < b for a, b in zip(listed, listed[1:])) else "it is not"))
    cond.append(("Z_0 lies inside N", _first([(i, i) for i in listed], lambda i: not 0 <= i < len(ext) or ext[i])))
    if cond[-1][1] or cond[-2][1]:
        return done()
    extra = None
    if blocks["certificate"] is not None:
        numbers, den = blocks["certificate"]
        part = check_certificate(B, ext, z0, numbers, den)
        cond += part
        out["certificate"] = "failed" if any(how for _, how in part) else "passed"
        out["certificate_denominator"] = den
        out["certificate_digits"] = max((len(str(abs(v))) for v in numbers), default=0)
        if len(numbers) == len(ext):
            extra = sum(1 for i in range(len(ext)) if not ext[i] and i not in z0 and numbers[i] > 0)
            say(f"  certificate: denominator {_short(den)}, largest numerator {out['certificate_digits']} digits, "
                f"{extra} colourings of N outside Z_0 with y > 0")
    else:
        cond.append(("certificate present", "no certificate block in the files"))
    on_z = None
    if blocks["witness"] is not None:
        numbers, den = blocks["witness"]
        part, on_z = check_witness(B, ext, z0, numbers, den)
        cond += part
        out["witness"] = "failed" if any(how for _, how in part) else "passed"
        out["witness_denominator"] = den
        out["witness_digits"] = max((len(str(abs(v))) for v in numbers), default=0)
        say(f"  witness: denominator {_short(den)}, largest numerator {out['witness_digits']} digits, "
            f"{on_z} colourings of Z_0 with Bx not 0")
    elif len(z0) != out["nonextending"]:
        cond.append(("witness present (Z_0 is not all of N)", "no witness block in the files"))
    if out["certificate"] == "passed" and out["witness"] == "passed":
        # 0 = x . B^T y = the sum of (Bx)(kappa) y(kappa) over N: no colouring can have both positive
        cond.append(("cross-check: y = 0 on N outside Z_0 and Bx = 0 on Z_0",
                     "" if extra == 0 and on_z == 0 else f"{extra} and {on_z} exceptions: THE CHECKER IS WRONG"))
    return done()


# --------------------------------------------------------------------------
# broken input must be rejected
# --------------------------------------------------------------------------

def selftest(ring: int, config: int, files=None, others: int = 2) -> bool:
    """Take files that pass, break them in the ways listed below, and see that
    every broken version is rejected. Prints one line per version; returns
    True if the good files pass and all broken versions are rejected.

    The good files are read, merged and written again as one text file in a
    temporary folder; that copy must pass too. Then, one at a time:
      certificate  one entry + 1 (the first in Z_0, the first in Ext, the last
                   entry); one entry's sign flipped; all signs flipped (B^T y
                   is still 0); denominator negated; denominator and all
                   entries negated (the same rational vector); denominator 0
      witness      the same, the single entries chosen among partitions that
                   fit some colouring of Ext (so that Bx must change there)
      Z_0          one colouring of N added; one colouring of Ext added; one
                   colouring removed (the first and the last)
      file         cut off in the middle, without its last line, without its
                   last byte, and (gzip) the compressed file cut in the middle;
                   the header naming another configuration
      other        the same vectors and Z_0 presented as those of up to
                   `others` other configurations of the ring size with a
                   different Ext, checked as that configuration. Z_0 then
                   usually does not lie in the other N and that alone
                   rejects it, so the same is tried with Z_0 cut down to the
                   other N: printed as a note and not counted, because no
                   theorem says that this must fail"""
    files = [Path(p) for p in (files or default_files(ring, config))]
    good = check(ring, config, files, show=False)
    print(f"selftest ring {ring} configuration {config}: the files as given: "
          + ("pass" if good["ok"] else "REJECTED " + "; ".join(good["failed"])))
    if not good["ok"]:
        return False
    data = [read_file(p) for p in files]
    z0 = data[0]["z0"]
    cert = next((d["certificate"] for d in data if d["certificate"]), None)
    wit = next((d["witness"] for d in data if d["witness"]), None)
    B, ext = relation_matrix(ring), extending(ring, config)
    non = [i for i in range(len(ext)) if not ext[i]]
    all_fine = True

    def trial(what, z=z0, c=cert, w=wit, as_config=config, said=None, raw=None, gz=False, expect_ok=False,
              counted=True):
        nonlocal all_fine
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / ("t.txt.gz" if gz else "t.txt")
            if raw is None:
                _write_bytes(path, _text(ring, as_config if said is None else said, z, c, w).encode("ascii"))
            else:
                path.write_bytes(raw)
            res = check(ring, as_config, [path], show=False)
        fine = res["ok"] == expect_ok
        verdict = "passes" if res["ok"] else "rejected: " + (res["failed"][0] if res["failed"] else "?")
        if counted:
            all_fine = all_fine and fine
        print(f"  {('ok ' if fine else 'WRONG') if counted else 'note '}  {what:<52} {verdict}")

    def changed(block, k, f):
        numbers, den = block
        return numbers[:k] + [f(numbers[k])] + numbers[k + 1:], den

    trial("unchanged copy (must pass)", expect_ok=True)
    trial("unchanged copy, gzip (must pass)", gz=True, expect_ok=True)
    numbers, den = cert
    spots = dict.fromkeys([z0[0] if z0 else 0, ext.index(True), len(numbers) - 1])
    for k in spots:
        trial(f"certificate: entry {k} + 1", c=changed(cert, k, lambda v: v + 1))
    k = next((i for i in (z0 or range(len(numbers))) if numbers[i] != 0), None)
    if k is None:
        print("  --     certificate: sign of one entry flipped: every entry is 0")
    else:
        trial(f"certificate: sign of entry {k} flipped", c=changed(cert, k, lambda v: -v))
    if z0:
        trial("certificate: all signs flipped", c=([-v for v in numbers], den))
    else:                                                     # then y = 0 on N, and -y is a certificate as well
        print("  --     certificate: all signs flipped: Z_0 is empty, so nothing must be positive")
    trial("certificate: denominator negated", c=(numbers, -den))
    trial("certificate: denominator and entries negated", c=([-v for v in numbers], -den))
    trial("certificate: denominator 0", c=(numbers, 0))
    trial("certificate: left out", c=None)
    if wit is not None:
        numbers, den = wit
        ext_rows = np.flatnonzero(np.array(ext))
        touches = [j for j in range(B.shape[1]) if B[ext_rows, j].any()]
        for k in dict.fromkeys([touches[0], touches[-1]]):
            trial(f"witness: entry {k} + 1", w=changed(wit, k, lambda v: v + 1))
        k = next((j for j in touches if numbers[j] != 0), None)
        if k is None:
            print("  --     witness: sign of one entry flipped: no non-zero entry on a partition that fits Ext")
        else:
            trial(f"witness: sign of entry {k} flipped", w=changed(wit, k, lambda v: -v))
        trial("witness: all signs flipped", w=([-v for v in numbers], den))
        trial("witness: denominator negated", w=(numbers, -den))
        trial("witness: denominator and entries negated", w=([-v for v in numbers], -den))
        trial("witness: denominator 0", w=(numbers, 0))
        if len(z0) != len(non):
            trial("witness: left out", w=None)
    else:
        print("  --     witness: none in the files (Z_0 is all of N), nothing to break")
    outside = [i for i in non if i not in set(z0)]
    if outside:
        trial(f"Z_0: colouring {outside[0]} of N added", z=sorted(z0 + [outside[0]]))
    else:
        print("  --     Z_0: a colouring of N added: Z_0 is all of N")
    trial(f"Z_0: colouring {ext.index(True)} of Ext added", z=sorted(z0 + [ext.index(True)]))
    for k in dict.fromkeys([z0[0], z0[-1]] if z0 else []):
        trial(f"Z_0: colouring {k} removed", z=[i for i in z0 if i != k])
    if not z0:
        print("  --     Z_0: a colouring removed: Z_0 is empty")
    if len(z0) > 1:
        trial("Z_0: listed in another order", raw=_text(ring, config, z0, cert, wit).replace(
            " ".join(map(str, z0)), " ".join(map(str, z0[1:] + z0[:1])), 1).encode("ascii"))
    text = _text(ring, config, z0, cert, wit).encode("ascii")
    trial("file: cut off in the middle", raw=text[: len(text) // 2])
    trial("file: last line ('end') missing", raw=text[:-4])
    trial("file: last byte missing", raw=text[:-1])
    trial("file: cut off inside the last number", raw=text[:-6] + b"\nend\n")
    packed = gzip.compress(text, mtime=0)
    trial("file: gzip, compressed bytes cut in the middle", raw=packed[: len(packed) // 2], gz=True)
    trial("file: a letter after the last number", raw=text[:-5] + b"x\nend\n")
    cfgs = [c for c in parse() if c.r == ring and c.index != config]
    trial(f"file: header says configuration {cfgs[0].index if cfgs else config + 1}",
          said=cfgs[0].index if cfgs else config + 1)
    used = 0
    for c in cfgs:
        if used == others:
            break
        if extending(ring, c.index) == ext:
            print(f"  --     other: configuration {c.index} has the same Ext, so the same vectors hold for it")
            continue
        used += 1
        trial(f"other: presented as configuration {c.index}", as_config=c.index)
        there = extending(ring, c.index)                      # not counted: nothing says this must fail
        trial(f"other: as {c.index}, Z_0 cut down to its N", z=[i for i in z0 if not there[i]],
              as_config=c.index, counted=False)
    print("selftest: " + ("every broken version was rejected" if all_fine else "SOMETHING WAS NOT AS IT MUST BE"))
    return all_fine


def main(argv) -> int:
    if len(argv) >= 3 and argv[0] == "selftest":
        return 0 if selftest(int(argv[1]), int(argv[2]), argv[3:]) else 1
    if len(argv) < 2:
        print(__doc__.split("\n\nWhat is checked")[0])
        return 1
    return check(int(argv[0]), int(argv[1]), argv[2:])["status"]


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
