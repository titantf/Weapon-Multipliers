#!/usr/bin/env python3
"""Build the pure x1000 weapon config from the safe x1000 config.

The safe x1000 config keeps some upsides lower than a true x1000, so that
busy servers stay under the Source entity limit (for example 78 extra
stickybombs instead of 7800). This script lifts those caps.

For every upside stat that the x10 config sets on an item, the pure value is
the x10 change scaled a further 100 times, the same linear method TF2x10 uses:
  percentage stats (1.0 means no change): 1 + 100 * (x10 - 1)
  additive stats (0 means no change):     100 * x10
The pure value replaces the safe value only when it is the stronger effect in
the same direction. Downsides, flags, item ids, particles and every stat the
x10 config does not set stay exactly as in the safe config, and so do on/off
flags and the stats listed in KEEP. A safe line whose comment holds [keep] is
a deliberate balance choice and is copied as it is.

Stat types come from items_game.txt (description_format and effect_type).

Usage: make_pure.py <items_game.txt> <x10.default.txt> <x1000 safe> <out> [--report]
"""
import re
import sys

TOKEN = re.compile(r'"((?:[^"\\]|\\.)*)"|(\{)|(\})|(//[^\n]*)')
LINE = re.compile(r'^(\s*)"([^"]+)"(\s+)"([^"]*)"(.*)$')

SCALE = 100  # x10 to x1000
PERCENT = {"value_is_percentage", "value_is_inverted_percentage"}
ADDITIVE = {"value_is_additive", "value_is_additive_percentage"}


def parse(text):
    """KeyValues text to nested lists of (key, value) pairs, in order."""
    stack = [[]]
    key = None
    for m in TOKEN.finditer(text):
        if m.group(4):
            continue
        if m.group(2):
            node = []
            stack[-1].append((key, node))
            stack.append(node)
            key = None
        elif m.group(3):
            stack.pop()
        elif key is None:
            key = m.group(1)
        else:
            stack[-1].append((key, m.group(1)))
            key = None
    return stack[0]


def attribute_types(items_game):
    game = dict(dict(parse(items_game))["items_game"])
    types = {}
    for _id, attr in game["attributes"]:
        a = dict(attr)
        if "name" in a:
            types[a["name"].lower()] = (a.get("description_format", ""), a.get("effect_type", ""))
    return types


def items(cfg):
    (_root, body), = parse(cfg)
    out = {}
    for item, attrs in body:
        out.setdefault(item, {}).update({k.lower(): v for k, v in attrs})
    return out


def num(s):
    try:
        return float(s)
    except ValueError:
        return None


def fmt_num(x):
    if abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return ("%.4f" % x).rstrip("0").rstrip(".")


# Stats that items_game lists as additive upsides but that hold an id, a
# flag, a fixed override or a rate in the other direction. They never scale.
KEEP = {
    "attach particle effect static",
    "kill eater score type",
    "mod max primary clip override",
    "mod see enemy health",
    "mod teleporter cost",
    "mult cloak rate",
    "mult decloak rate",
    "no self blast dmg",
    "set bonus: calling card on kill",
    "set bonus: custom taunt particle attr",
}


def pure_value(attr, x10_value, safe_value, types):
    """Return the uncapped value, or None when the safe value stays."""
    fmt, effect = types.get(attr, ("", ""))
    if effect != "positive" or attr in KEEP:
        return None
    v, s = num(x10_value), num(safe_value)
    if v is None or s is None:
        return None
    if fmt in ADDITIVE and v in (0.0, 1.0):
        return None  # on/off flag
    if fmt in PERCENT:
        neutral, pure = 1.0, 1 + SCALE * (v - 1)
        better = -1 if fmt == "value_is_inverted_percentage" else 1
    elif fmt in ADDITIVE:
        neutral, pure, better = 0.0, SCALE * v, 1
    else:
        return None
    want, have = pure - neutral, s - neutral
    if want * better <= 0:
        return None  # an upside stat used as a downside on this item
    if want * have < 0 or abs(want) <= abs(have) + 1e-9:
        return None
    return fmt_num(pure)


def build(types, x10, safe_text):
    """Rewrite the safe config line by line so its order and comments stay."""
    out, report = [], []
    item, depth = None, 0
    for line in safe_text.replace("\r\n", "\n").split("\n"):
        bare = line.split("//")[0].strip()
        m = LINE.match(line)
        if depth == 1 and m is None and re.fullmatch(r'"[^"]*"', bare):
            item = bare.strip('"')
        elif bare == "{":
            depth += 1
        elif bare == "}":
            depth -= 1
            if depth < 2:
                item = None
        elif depth == 2 and item is not None and m:
            indent, attr, gap, value, _rest = m.groups()
            src = x10.get(item, {}).get(attr.lower())
            if "[keep]" in _rest:
                src = None
            new = None if src is None else pure_value(attr.lower(), src, value, types)
            if new is not None:
                report.append((item, attr, value, new))
                line = '%s"%s"%s"%s" //pure x1000, safe build: %s' % (indent, attr, gap, new, value)
        out.append(line)
    return "\n".join(out), report


def main():
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    ig, x10p, safep, outp = sys.argv[1:5]
    read = lambda p: open(p, encoding="utf-8", errors="replace").read()
    types = attribute_types(read(ig))
    text, report = build(types, items(read(x10p)), read(safep))
    with open(outp, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    if "--report" in sys.argv:
        for row in report:
            print("\t".join(row))
    print("lifted %d caps" % len(report), file=sys.stderr)


if __name__ == "__main__":
    main()
