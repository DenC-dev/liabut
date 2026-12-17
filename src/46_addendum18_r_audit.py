"""Extract the existing focal-lect PMP *R records without collapsing Lakalei and Idaté.

This is a descriptive audit, not a sound-change verdict. The expert and automatic
atlases may overlap in source material; their rows are not independent samples.
A second output preserves source-table cognacy and initial/medial position.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DER = ROOT / "derived" / "reflex_atlas"
OUT = ROOT / "results" / "literature" / "e58_r_reflex_audit.csv"
SOURCE_FORMS = ROOT / "derived" / "ge2026_tables" / "forms.csv"
SOURCE_OUT = ROOT / "results" / "literature" / "e58_r_source_audit.csv"
FOCAL = {"idat1237", "laka1255"}

def interpretation(value):
    if pd.isna(value) or str(value).strip() in {"", "-"}:
        return "zero"
    if str(value).strip() == "r":
        return "r-retained"
    return "other-reflex"

def main():
    expert = pd.read_csv(DER / "expert_tokens.csv", dtype=str).fillna("")
    automatic = pd.read_csv(DER / "automatic_tokens.csv", dtype=str).fillna("")
    e = expert[(expert["Target"] == "R") & expert["Glottocode"].isin(FOCAL)].copy()
    e = e.assign(
        source_type="expert",
        source_file="derived/reflex_atlas/expert_tokens.csv",
        lect=e["Language"],
        etymon=e["Etymon"],
        concept="",
        reflex_raw=e["Reflex"],
        reflex_interpretation=e["Reflex"].map(interpretation),
        source_note=e["Source"],
        ned="",
    )
    a = automatic[(automatic["Target"] == "R") & automatic["Glottocode"].isin(FOCAL)].copy()
    a = a.assign(
        source_type="automatic",
        source_file="derived/reflex_atlas/automatic_tokens.csv",
        lect=a["Lect_ID"],
        etymon="*" + a["PMP"],
        table="",
        caption="",
        reflex_raw=a["Reflex"],
        reflex_interpretation=a["Reflex"].map(interpretation),
        source_note="",
    )
    e = e.rename(columns={"Table": "table", "Caption": "caption", "Form_ID": "form_id",
                         "Form": "form", "Target": "target", "Position": "position",
                         "Glottocode": "glottocode"})
    a = a.rename(columns={"Form_ID": "form_id", "Form": "form", "Target": "target",
                         "Position": "position", "Glottocode": "glottocode",
                         "Concept_ID": "concept", "NED": "ned"})
    columns = ["source_type", "source_file", "lect", "glottocode", "table", "caption",
               "form_id", "etymon", "concept", "form", "target", "position",
               "reflex_raw", "reflex_interpretation", "source_note", "ned"]
    result = pd.concat([e[columns], a[columns]], ignore_index=True)
    result = result.sort_values(["lect", "source_type", "etymon"], kind="stable")
    result.to_csv(OUT, index=False)
    print(f"Wrote {len(result)} rows to {OUT}")

    source = pd.read_csv(SOURCE_FORMS, dtype=str).fillna("")
    source = source[(source["Targets"] == "R") & source["Glottocode"].isin(FOCAL)].copy()
    source["target_position"] = source["Etymon_Marked"].map(
        lambda value: "initial" if str(value).startswith("*⟦R⟧") else "medial"
    )
    source_columns = ["Table", "Caption", "File", "Column", "Gloss", "Etymon",
                      "Etymon_Marked", "Targets", "target_position", "Language",
                      "Glottocode", "Form", "Form_Marked", "Cognate", "Highlighted"]
    source = source[source_columns].rename(columns={
        "Table": "table", "Caption": "caption", "File": "file", "Column": "column",
        "Gloss": "gloss", "Etymon": "etymon", "Etymon_Marked": "etymon_marked",
        "Targets": "target", "Language": "language", "Glottocode": "glottocode",
        "Form": "form", "Form_Marked": "form_marked", "Cognate": "cognate",
        "Highlighted": "highlighted"
    })
    source.to_csv(SOURCE_OUT, index=False)
    print(f"Wrote {len(source)} source-table rows to {SOURCE_OUT}")
    print(source.groupby(["target_position", "language", "cognate"]).size().to_string())

if __name__ == "__main__":
    main()
