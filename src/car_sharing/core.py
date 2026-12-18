"""Car-sharing plan comparison core (pure, testable)."""
def r2(x): return round(float(x) + 1e-9, 2)
def compare(data):
    trips = data.get("trips", []); plans = data.get("plans", []); zones = set(data.get("zones", []))
    if not plans: raise ValueError("at least one plan is required")
    total_km = sum(float(t["km"]) for t in trips)
    total_min = sum(float(t["minutes"]) for t in trips)
    outside = [t for t in trips if zones and t.get("zone") not in zones]
    rows = []
    for p in plans:
        billable = max(0.0, total_min - float(p.get("included_minutes", 0)))
        cost = (float(p.get("monthly", 0)) + billable * float(p["per_minute"])
                + total_km * float(p["per_km"]) + len(outside) * float(p.get("zone_fee", 0)))
        rows.append({"label": str(p["name"]), "value": r2(cost),
                     "detail": "monthly %.2f + %g billable min + %.1f km + %d out-of-zone fees" % (
                         float(p.get("monthly", 0)), billable, total_km, len(outside))})
    rows.sort(key=lambda r: r["value"])
    notes = []
    if outside:
        notes.append("%d trip(s) end outside the home zones (%s): %s" % (
            len(outside), ", ".join(sorted(zones)), ", ".join(str(t["label"]) for t in outside)))
    else:
        notes.append("All trips end inside the home zones.")
    notes.append("Cheapest plan for this notebook: %s." % rows[0]["label"])
    return {"rows": rows, "notes": notes, "summary": {
        "cheapest_plan": rows[0]["label"], "cheapest_cost": rows[0]["value"],
        "savings_vs_priciest": r2(rows[-1]["value"] - rows[0]["value"]),
        "total_km": r2(total_km), "total_minutes": int(total_min),
        "out_of_zone_trips": len(outside)}}
DEMO = {'zones': ['Centro', 'Pinheiros', 'Moema'], 'trips': [{'label': 'Airport run', 'km': 42, 'minutes': 65, 'zone': 'Guarulhos'}, {'label': 'Groceries', 'km': 6, 'minutes': 38, 'zone': 'Pinheiros'}, {'label': 'Office', 'km': 11, 'minutes': 34, 'zone': 'Centro'}, {'label': 'Beach day', 'km': 88, 'minutes': 540, 'zone': 'Santos'}, {'label': 'Pharmacy', 'km': 3, 'minutes': 18, 'zone': 'Moema'}, {'label': 'Dinner', 'km': 8, 'minutes': 150, 'zone': 'Pinheiros'}], 'plans': [{'name': 'Flex', 'monthly': 0, 'per_minute': 0.85, 'per_km': 1.1, 'included_minutes': 0, 'zone_fee': 25}, {'name': 'Plus', 'monthly': 49, 'per_minute': 0.55, 'per_km': 0.85, 'included_minutes': 120, 'zone_fee': 15}, {'name': 'Pro', 'monthly': 119, 'per_minute': 0.35, 'per_km': 0.6, 'included_minutes': 400, 'zone_fee': 0}]}
def demo_result(): return compare(DEMO)
