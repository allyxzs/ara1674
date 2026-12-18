"""ara1674 — Seed Bank Planner: seed saving, viability and germination planner.

Local-first, standard library only. Demo data is fictional and fixed
(reference date 2026-12-18) so output is deterministic offline.
value = Packets; secondary = Germination (%).
"""
PORT = 16740
DEMO = [
    {"name": "Tomato 'heirloom'", "value": 24, "secondary": 88},
    {"name": "Common bean", "value": 31, "secondary": 92},
    {"name": "Maize landrace", "value": 18, "secondary": 81},
    {"name": "Pumpkin", "value": 12, "secondary": 85},
    {"name": "Lettuce mix", "value": 27, "secondary": 76},
    {"name": "Native wildflower", "value": 40, "secondary": 64},
]

def analyze(items):
    """Summarize records: total, average, top record and its share."""
    s = {"agent": "ara1674", "count": len(items), "total": 0, "average": 0,
          "top": "", "top_value": 0, "top_share_pct": 0,
          "secondary_average": 0, "reference_date": "2026-12-18"}
    if not items:
        return s
    total = sum(i["value"] for i in items)
    top = max(items, key=lambda i: i["value"])
    s.update(total=round(total, 2), average=round(total / len(items), 2),
             secondary_average=round(sum(i["secondary"] for i in items) / len(items), 2),
             top=top["name"], top_value=top["value"],
             top_share_pct=round(top["value"] / total * 100, 1) if total else 0)
    return s

def helper(a, b):
    """Adjusted viability (%) (%), from Germination (%) (a) and Seed age (years) (b)."""
    return a * 1 + b * -3 + (0)

def level(v):
    """Classify a helper result: low / moderate / high."""
    return "low" if v < 50 else "moderate" if v < 80 else "high"

def demo():
    return {"agent": "ara1674", "name": "Seed Bank Planner", "reference_date": "2026-12-18",
             "items": DEMO, "summary": analyze(DEMO)}

def grafico():
    """Deterministic SVG bar chart of the demo records."""
    mx = max(i["value"] for i in DEMO)
    bars = ""
    for idx, it in enumerate(DEMO):
        hgt = it["value"] / mx * 220
        x = 70 + idx * 105
        val = int(it["value"]) if float(it["value"]).is_integer() else it["value"]
        bars += (f'<rect x="{x}" y="{280-hgt:.1f}" width="62" height="{hgt:.1f}" rx="8" fill="#fbbf24"/>'
                 f'<text x="{x+31}" y="302" fill="#dbe7ff" font-size="12" text-anchor="middle">{it["name"][:16]}</text>'
                 f'<text x="{x+31}" y="{268-hgt:.1f}" fill="#fff" font-size="14" text-anchor="middle">{val}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="760" height="340" viewBox="0 0 760 340">'
            '<rect width="760" height="340" fill="#070a12"/>'
            f'<text x="30" y="38" fill="#fff" font-size="24" font-family="sans-serif">ara1674 — Seed Bank Planner</text>'
            f'<text x="30" y="62" fill="#fbbf24" font-size="15" font-family="sans-serif">Packets</text>'
            + bars + "</svg>\n")
