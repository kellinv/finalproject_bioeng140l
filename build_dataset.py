#!/usr/bin/env python3
"""Validate the curated design table and regenerate summary tables."""
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "designs.csv", dtype=str)
features = ["quorum_sensing","hypoxia_sensing","glucose_sensing","external_inducer",
            "lysis_release","secretion","surface_display","metabolic_rewiring",
            "auxotrophy_or_toxin_antitoxin","genomic_integration"]
for f in features:
    bad = set(df[f].dropna()) - {"0","1","NR"}
    if bad: raise ValueError(f"{f}: unexpected values {bad}")
summary=[]
for f in features:
    known=df[f][df[f].isin(["0","1"])]
    present=(known=="1").sum()
    summary.append({"feature":f,"present":int(present),"determinable":len(known),
                    "fraction_present":present/len(known) if len(known) else None})
pd.DataFrame(summary).to_csv(ROOT/"data"/"feature_summary.csv",index=False)
print(f"Validated {len(df)} designs; wrote feature_summary.csv")
