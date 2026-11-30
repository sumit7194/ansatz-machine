#!/usr/bin/env python3
"""v1.4.1 release step (b) (the Bridge's order): after the dataset's NEW VERSION is published and its DOI minted, fill it
in before the tag, so no placeholder goes public. Edits, each asserted to apply exactly once:
  - docs/zenodo_description_v1.4.1.html and .zenodo.json's description: the "[RELEASE: the new dataset version's DOI]"
    placeholder becomes a doi: link (the two must stay identical; checked);
  - CITATION.cff: an identifier for the new dataset version;
  - RELEASE_NOTES_v1.4.1.md: the dataset version DOI on the raw-outputs line.
Refuses (exit 1) on a malformed DOI, any assertion failure, or a placeholder left anywhere. Run from the repo root.
    python3 tools/fill_dataset_doi.py 10.5281/zenodo.NNNNNNNN"""
import json
import re
import sys

doi = sys.argv[1].strip()
if not re.fullmatch(r"10\.5281/zenodo\.\d{6,10}", doi):
    sys.exit(f"refused: {doi!r} is not a Zenodo DOI")
PH = "[RELEASE: the new dataset version's DOI]"
link = f'dataset version <a href="https://doi.org/{doi}">doi:{doi}</a>'


def sub(path, old, new):
    s = open(path).read()
    if s.count(old) != 1:
        sys.exit(f"refused: {path}: expected exactly one {old[:50]!r}, found {s.count(old)}")
    open(path, "w").write(s.replace(old, new))


sub("docs/zenodo_description_v1.4.1.html", PH, link)
d = json.load(open(".zenodo.json"))
if d["description"].count(PH) != 1:
    sys.exit("refused: .zenodo.json description: expected exactly one placeholder")
d["description"] = d["description"].replace(PH, link)
json.dump(d, open(".zenodo.json", "w"), indent=2, ensure_ascii=False)
open(".zenodo.json", "a").write("\n")
sub("CITATION.cff", "identifiers:\n",
    f'identifiers:\n  - type: doi\n    value: "{doi}"\n    description: "Dataset, new version for v1.4.1: the raw per-cell '
    f'CAPD outputs, including v1.4.1\'s F1-F3 (checked against data/nve/route1_check/release/'
    f'RAW_EVIDENCE_MANIFEST_v1.4.1_additions.sha256)"\n')
sub("RELEASE_NOTES_v1.4.1.md", "They go to a new version of the raw-output\n     dataset record as",
    f"They go to a new version of the raw-output\n     dataset record, doi:{doi}, as")
html = open("docs/zenodo_description_v1.4.1.html").read().strip()
z = json.load(open(".zenodo.json"))
left = [p for p in ("docs/zenodo_description_v1.4.1.html", ".zenodo.json", "CITATION.cff", "RELEASE_NOTES_v1.4.1.md")
        if "[RELEASE:" in open(p).read()]
if left or z["description"] != html:
    sys.exit(f"refused: placeholder left in {left} or description != docs html")
print(f"filled {doi}: docs html, .zenodo.json (description == docs html), CITATION.cff, RELEASE_NOTES_v1.4.1.md; "
      f"no placeholder left")
