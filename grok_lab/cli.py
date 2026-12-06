import argparse
import json
import sys
from collections import Counter

from .engine import Grok, GrokError, load_custom
from .patterns import BUILTIN


def _grok(args):
    custom = load_custom(args.patterns_file) if args.patterns_file else None
    return Grok(args.pattern, custom)


def _lines(path):
    if path in (None, "-"):
        yield from sys.stdin
    else:
        with open(path, encoding="utf-8", errors="replace") as f:
            yield from f


def cmd_parse(args):
    g = _grok(args)
    bad = 0
    for line in _lines(args.file):
        r = g.match(line)
        if r is None:
            bad += 1
            continue
        print(json.dumps(r, ensure_ascii=False))
    if bad:
        print(f"# {bad} lineas no matchearon", file=sys.stderr)


def cmd_top(args):
    g = _grok(args)
    c, bad = Counter(), 0
    for line in _lines(args.file):
        r = g.match(line)
        if r is None:
            bad += 1
        elif args.field not in r:
            raise GrokError(f"el patron no define el campo '{args.field}'")
        else:
            c[r[args.field]] += 1
    for val, n in c.most_common(args.n):
        print(f"{n:>6}  {val}")
    if bad:
        print(f"# {bad} lineas no matchearon", file=sys.stderr)


def cmd_check(args):
    """Cuantas lineas matchean y muestra las primeras que fallan."""
    g = _grok(args)
    ok, fails = 0, []
    for i, line in enumerate(_lines(args.file), 1):
        if g.match(line):
            ok += 1
        else:
            fails.append((i, line.rstrip("\n")))
    total = ok + len(fails)
    print(f"{ok}/{total} lineas matchean")
    for i, l in fails[:args.show]:
        print(f"  linea {i}: {l}")
    return 0 if not fails else 1


def cmd_patterns(args):
    for k in sorted(BUILTIN):
        print(f"{k:20} {BUILTIN[k]}")


def main(argv=None):
    p = argparse.ArgumentParser(prog="grok-lab", description="Parseo de logs con patrones Grok")
    sub = p.add_subparsers(dest="cmd", required=True)

    def common(sp):
        sp.add_argument("pattern", help="ej: '%%{COMBINEDAPACHELOG}'")
        sp.add_argument("file", nargs="?", help="archivo de log (o - para stdin)")
        sp.add_argument("-p", "--patterns-file", help="archivo con patrones propios")

    s = sub.add_parser("parse", help="convierte cada linea a JSON"); common(s); s.set_defaults(f=cmd_parse)
    s = sub.add_parser("top", help="valores mas frecuentes de un campo"); common(s)
    s.add_argument("-f", "--field", required=True); s.add_argument("-n", type=int, default=10)
    s.set_defaults(f=cmd_top)
    s = sub.add_parser("check", help="verifica cuantas lineas matchean"); common(s)
    s.add_argument("--show", type=int, default=5); s.set_defaults(f=cmd_check)
    s = sub.add_parser("patterns", help="lista patrones incluidos"); s.set_defaults(f=cmd_patterns)

    args = p.parse_args(argv)
    try:
        return args.f(args) or 0
    except (GrokError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
