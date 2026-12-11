#!/usr/bin/env python3
"""Identify inter-chain heavy-atom contacts in a PDB complex."""
from __future__ import annotations

import argparse
import csv
from pathlib import Path


FIELDS = [
    "atom_serial_1", "atom_name_1", "residue_name_1", "chain_1", "residue_id_1",
    "atom_serial_2", "atom_name_2", "residue_name_2", "chain_2", "residue_id_2", "distance_A",
]
RESIDUE_FIELDS = ["antigen_residue", "antigen_residue_id", "antigen_chain", "antibody_residue", "antibody_residue_id", "antibody_chain"]


def read_atoms(path: Path, chains: set[str]) -> list[dict]:
    """Read ATOM records, excluding hydrogens and alternate locations other than blank/A."""
    atoms = []
    with path.open() as handle:
        for line in handle:
            if not line.startswith("ATOM") or line[21].strip() not in chains:
                continue
            if line[16] not in (" ", "A"):
                continue
            element = line[76:78].strip().upper()
            atom_name = line[12:16].strip()
            if element == "H" or (not element and atom_name.startswith("H")):
                continue
            try:
                atoms.append({
                    "serial": int(line[6:11]), "atom": atom_name, "residue": line[17:20].strip(),
                    "chain": line[21].strip(), "residue_id": line[22:27].strip(),
                    "xyz": (float(line[30:38]), float(line[38:46]), float(line[46:54])),
                })
            except ValueError as error:
                raise ValueError(f"Cannot parse ATOM record: {line.rstrip()}") from error
    return atoms


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdb", type=Path)
    parser.add_argument("--antigen-chains", required=True, help="Antigen chain IDs, e.g. AB or A,B")
    parser.add_argument("--antibody-chains", required=True, help="Antibody chain IDs, e.g. EG or E,G")
    parser.add_argument("--cutoff", type=float, default=4.0, help="Heavy-atom cutoff in Å (default: 4.0)")
    parser.add_argument("--outdir", type=Path, default=Path("results"))
    args = parser.parse_args()
    if args.cutoff <= 0:
        parser.error("--cutoff must be positive")

    antigen = read_atoms(args.pdb, set(args.antigen_chains.replace(",", "")))
    antibody = read_atoms(args.pdb, set(args.antibody_chains.replace(",", "")))
    if not antigen or not antibody:
        parser.error("No atoms found for one or both chain groups; check PDB chain IDs.")

    args.outdir.mkdir(parents=True, exist_ok=True)
    output = args.outdir / "atom_contacts.csv"
    residue_output = args.outdir / "residue_contacts.csv"
    cutoff_sq = args.cutoff ** 2
    count = 0
    residue_pairs: set[tuple[str, str, str, str, str, str]] = set()
    with output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        for ag in antigen:
            for ab in antibody:
                dx, dy, dz = (ag["xyz"][i] - ab["xyz"][i] for i in range(3))
                squared_distance = dx * dx + dy * dy + dz * dz
                if squared_distance < cutoff_sq:
                    writer.writerow({
                        "atom_serial_1": ag["serial"], "atom_name_1": ag["atom"],
                        "residue_name_1": ag["residue"], "chain_1": ag["chain"], "residue_id_1": ag["residue_id"],
                        "atom_serial_2": ab["serial"], "atom_name_2": ab["atom"],
                        "residue_name_2": ab["residue"], "chain_2": ab["chain"], "residue_id_2": ab["residue_id"],
                        "distance_A": f"{squared_distance ** 0.5:.2f}",
                    })
                    residue_pairs.add((ag["residue"], ag["residue_id"], ag["chain"], ab["residue"], ab["residue_id"], ab["chain"]))
                    count += 1
    with residue_output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=RESIDUE_FIELDS)
        writer.writeheader()
        for pair in sorted(residue_pairs):
            writer.writerow(dict(zip(RESIDUE_FIELDS, pair)))
    print(f"Wrote {count:,} heavy-atom contacts and {len(residue_pairs):,} residue pairs to {args.outdir}")


if __name__ == "__main__":
    main()
