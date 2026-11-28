#!/usr/bin/env python3
"""
Update sold counts and prices in tools/build_products.py from an AliExpress
store snapshot, and report what is new or gone.

Snapshot: one product per line, "item_id|sold|rm_now|rm_was[|anything]",
scraped from https://www.aliexpress.com/store/1102898055/pages/all-items.html
(lines starting with # are ignored). Products are matched by their ali= id.

- sold: updated for every matched product ("New" when 0).
- prices: updated only for products priced from the store's RM prices
  (RM x RATE); the original hand-priced products in ORIGINAL_USD keep theirs.
- prints store IDs not on the site, and site products missing from the store.
  New products still have to be added to PRODUCTS by hand.

Usage:  python3 tools/sync_store.py snapshot.txt
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "build_products.py")
RATE = 0.21  # USD per RM
ORIGINAL_USD = {"s800-flux", "nc559-noclean", "nc559-bga", "flux-100g", "rosin-30g",
                "zj18-rosin", "solderwire-300cm", "solderball-sac305", "pcb-redglue",
                "usb-iron", "rl403-lowtemp", "magnifier"}


def read_snapshot(path):
    rows = {}
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        ali, sold, now, was = line.split("|")[:4]
        rows[ali] = (int(sold or 0), float(now), float(was))
    return rows


def block_span(s, start):
    nxt = s.find("\n P(slug=", start + 1)
    return start, (s.find("\n]\n", start) if nxt == -1 else nxt)


def set_field(s, start, field, value):
    i, e = block_span(s, start)
    blk, n = re.subn(r'\b%s="[^"]*"' % field, '%s="%s"' % (field, value), s[i:e], count=1)
    assert n == 1, (s[i:i + 60], field)
    return s[:i] + blk + s[e:]


def main(path):
    snap = read_snapshot(path)
    s = open(SRC, encoding="utf-8").read()
    site = dict(re.findall(r'P\(slug="([^"]+)", ali="(\d+)"', s))  # slug -> ali
    by_ali = {a: slug for slug, a in site.items()}
    changed = 0
    for ali, (sold, rm_now, rm_was) in snap.items():
        slug = by_ali.get(ali)
        if not slug:
            continue
        start = s.index('P(slug="%s"' % slug)
        before = s
        s = set_field(s, start, "sold", "%d sold" % sold if sold else "New")
        if slug not in ORIGINAL_USD:
            s = set_field(s, start, "now", "%.2f" % round(rm_now * RATE, 2))
            s = set_field(s, start, "was", "%.2f" % round(rm_was * RATE, 2))
            s = set_field(s, start, "save", str(round((rm_was - rm_now) / rm_was * 100)))
        changed += s != before
    open(SRC, "w", encoding="utf-8").write(s)
    print("updated %d of %d matched products" % (changed, sum(a in by_ali for a in snap)))
    new = [a for a in snap if a not in by_ali]
    gone = [slug for slug, a in site.items() if a not in snap]
    print("on store, not on site (%d): %s" % (len(new), " ".join(new) or "-"))
    print("on site, not on store (%d): %s" % (len(gone), " ".join(gone) or "-"))


if __name__ == "__main__":
    main(sys.argv[1])
