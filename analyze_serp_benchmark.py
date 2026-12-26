#!/usr/bin/env python3
"""Reproduce headline statistics from 01_amazon_us_serp_listings_2027.csv (Python 3.9+ stdlib only)."""
import csv, statistics
from collections import defaultdict

with open("01_amazon_us_serp_listings_2027.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

n = len(rows)
sp = [r for r in rows if r["is_sponsored"] == "1"]
org = [r for r in rows if r["is_sponsored"] == "0"]

print(f"Total Page-1 listings: {n:,} | Unique ASINs: {len({r['asin'] for r in rows}):,} | Keywords: {len({r['keyword'] for r in rows})}")
print(f"Sponsored: {len(sp):,} ({len(sp)/n*100:.1f}%) | Organic: {len(org):,} ({len(org)/n*100:.1f}%)")
sp_rev = [int(r["review_count"]) for r in sp if r["review_count"]]
org_rev = [int(r["review_count"]) for r in org if r["review_count"]]
sp_pr = [float(r["price_usd"]) for r in sp if r["price_usd"]]
org_pr = [float(r["price_usd"]) for r in org if r["price_usd"]]
print(f"Median reviews: Sponsored={int(statistics.median(sp_rev)):,} vs Organic={int(statistics.median(org_rev)):,} ({statistics.median(org_rev)/statistics.median(sp_rev):.1f}x)")
print(f"Median price:   Sponsored=${statistics.median(sp_pr):.2f} vs Organic=${statistics.median(org_pr):.2f}")

by_cat = defaultdict(list)
for r in rows:
    by_cat[r["category"]].append(r)

print("\nCategory Ad Density:")
for cat, items in sorted(by_cat.items(), key=lambda kv: -sum(x["is_sponsored"]=="1" for x in kv[1])/len(kv[1])):
    sp_pct = sum(x["is_sponsored"]=="1" for x in items) / len(items) * 100
    pr_pct = sum(x["is_prime"]=="1" for x in items) / len(items) * 100
    print(f"  {cat:26s} | n={len(items):4d} | Sponsored={sp_pct:4.1f}% | Prime={pr_pct:4.1f}%")
