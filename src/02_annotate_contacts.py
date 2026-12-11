#!/usr/bin/env python3
"""Classify candidate antibody-antigen contacts and summarize residue pairs."""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

BACKBONE = {"N", "CA", "C", "O", "OXT"}
POSITIVE = {"ARG": {"NH1", "NH2", "NE"}, "LYS": {"NZ"}, "HIS": {"ND1", "NE2"}}
NEGATIVE = {"ASP": {"OD1", "OD2"}, "GLU": {"OE1", "OE2"}}
HYDROPHOBIC = {"ALA", "VAL", "LEU", "ILE", "MET", "PHE", "TRP", "PRO", "TYR"}
AROMATIC = {"PHE", "TYR", "TRP", "HIS"}


def parse_antibodies(text: str) -> dict[str, str]:
    mapping = {}
    for item in text.split(";"):
        try:
            name, chains = item.split(":", 1)
        except ValueError as error:
            raise ValueError("Use --antibodies 'name:A,B;name2:E,G'") from error
        for chain in chains.replace(",", ""):
            mapping[chain] = name.strip()
    if not mapping:
        raise ValueError("At least one antibody chain is required")
    return mapping


def interaction_type(ag_res: str, ag_atom: str, ab_res: str, ab_atom: str, distance: float) -> str:
    labels = []
    if distance <= 3.5 and ag_atom.startswith(("N", "O")) and ab_atom.startswith(("N", "O")):
        labels.append("Hydrogen bond candidate")
    ag_positive = ag_atom in POSITIVE.get(ag_res, set())
    ab_positive = ab_atom in POSITIVE.get(ab_res, set())
    ag_negative = ag_atom in NEGATIVE.get(ag_res, set())
    ab_negative = ab_atom in NEGATIVE.get(ab_res, set())
    if distance <= 4.0 and ((ag_positive and ab_negative) or (ag_negative and ab_positive)):
        labels.append("Salt bridge candidate")
    ag_hydrophobic = ag_res in HYDROPHOBIC and (ag_atom.startswith("C") and ag_atom not in BACKBONE or ag_atom == "SD")
    ab_hydrophobic = ab_res in HYDROPHOBIC and (ab_atom.startswith("C") and ab_atom not in BACKBONE or ab_atom == "SD")
    if distance <= 4.0 and ag_hydrophobic and ab_hydrophobic:
        labels.append("Hydrophobic contact candidate")
    ag_aromatic = ag_res in AROMATIC and ag_atom not in BACKBONE and ag_atom[0] in {"C", "N"}
    ab_aromatic = ab_res in AROMATIC and ab_atom not in BACKBONE and ab_atom[0] in {"C", "N"}
    if ag_aromatic and ab_aromatic:
        labels.append("Aromatic contact candidate")
    if (ag_positive and ab_aromatic) or (ab_positive and ag_aromatic):
        labels.append("Cation-pi candidate")
    return "; ".join(labels) or "Close contact"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("contacts", type=Path, help="atom_contacts.csv from 01_find_contacts.py")
    parser.add_argument("--antibodies", required=True, help="e.g. 'KX-48:A,B;KX-107:E,G'")
    parser.add_argument("--outdir", type=Path, default=Path("results"))
    args = parser.parse_args()
    chain_to_antibody = parse_antibodies(args.antibodies)
    df = pd.read_csv(args.contacts, dtype={"chain_1": str, "chain_2": str, "residue_id_1": str, "residue_id_2": str})
    required = {"atom_name_1", "residue_name_1", "chain_1", "residue_id_1", "atom_name_2", "residue_name_2", "chain_2", "residue_id_2", "distance_A"}
    missing = required - set(df.columns)
    if missing:
        parser.error(f"Input is missing columns: {', '.join(sorted(missing))}")
    if df["chain_1"].isin(chain_to_antibody).any():
        parser.error("Expected antigen in chain_1 and antibody in chain_2. Run step 01 with matching chain groups.")
    if not df["chain_2"].isin(chain_to_antibody).all():
        parser.error("Some chain_2 values are absent from --antibodies.")

    renamed = df.rename(columns={
        "residue_name_1": "antigen_residue", "residue_id_1": "antigen_residue_id", "chain_1": "antigen_chain", "atom_name_1": "antigen_atom",
        "residue_name_2": "antibody_residue", "residue_id_2": "antibody_residue_id", "chain_2": "antibody_chain", "atom_name_2": "antibody_atom",
    }).copy()
    renamed["antibody"] = renamed["antibody_chain"].map(chain_to_antibody)
    renamed["interaction_type"] = renamed.apply(lambda row: interaction_type(
        row.antigen_residue, row.antigen_atom, row.antibody_residue, row.antibody_atom, float(row.distance_A)), axis=1)
    renamed["backbone_or_sidechain"] = renamed.apply(lambda row: "backbone-backbone" if row.antigen_atom in BACKBONE and row.antibody_atom in BACKBONE else "sidechain-sidechain" if row.antigen_atom not in BACKBONE and row.antibody_atom not in BACKBONE else "backbone-sidechain", axis=1)
    args.outdir.mkdir(parents=True, exist_ok=True)
    annotated = args.outdir / "annotated_contacts.csv"
    renamed.to_csv(annotated, index=False)

    pairs = (renamed.groupby(["antibody", "antigen_chain", "antigen_residue", "antigen_residue_id", "antibody_chain", "antibody_residue", "antibody_residue_id"], as_index=False)
             .agg(min_distance_A=("distance_A", "min"), interaction_types=("interaction_type", lambda x: "; ".join(sorted(set("; ".join(x).split("; "))))), atom_contact_count=("distance_A", "size"))
             .sort_values(["antibody", "min_distance_A", "atom_contact_count"], ascending=[True, True, False]))
    pairs.to_csv(args.outdir / "residue_pair_summary.csv", index=False)
    print(f"Wrote {annotated} and {args.outdir / 'residue_pair_summary.csv'}")


if __name__ == "__main__":
    main()
