"""Check the public CSV export offline. Report locations, never cell values."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(ok, location):
    if not ok:
        raise ValueError(f"Invalid release at {location}")


def rows(table, fields):
    path = ROOT / "data" / f"{table}_ptBR.csv"
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        headers = reader.fieldnames or []
        require(set(fields) <= set(headers) and len(headers) == len(set(headers)), path.name)
        count = 0
        for row in reader:
            location = f"{path.name} line {reader.line_num}"
            require(None not in row and None not in row.values(), location)
            require(all(row[key].strip() for key in fields), location)
            yield location, row
            count += 1
        require(count > 0, path.name)
        print(path.name, count)


def check():
    for name in ("NOTICE", "LICENSE", "README.md", "README.en.md", "CHANGELOG.md"):
        require((ROOT / name).read_text(encoding="utf-8").strip(), name)
    concepts = {}
    for table in ("occupations", "skills", "ISCOGroups", "skillGroups"):
        ids = concepts[table] = set()
        for location, row in rows(table, ("conceptUri", "preferredLabelPtBR")):
            require(row["conceptUri"] not in ids, location)
            ids.add(row["conceptUri"])
            if table == "occupations":
                require("cbo2002Code" in row and "cbo2002Relation" in row, location)
                require(re.fullmatch(r"(?:[0-9]{6})?", row["cbo2002Code"]), location)

    # ISCO groups carry their labels only in the ISCO table.
    all_ids = concepts["occupations"] | concepts["skills"] | concepts["skillGroups"]
    preferred = set()
    for location, row in rows("labels", ("conceptUri", "label", "role", "source")):
        uri = row["conceptUri"]
        require(uri in all_ids, location)
        if row["role"] == "preferred":
            require(uri not in preferred, location)
            preferred.add(uri)
    require(preferred == all_ids, "preferred label coverage")

    skills = concepts["skills"]
    occupations = concepts["occupations"]
    for table, left, right, source, target in (
        ("occupationSkillRelations", "occupationUri", "skillUri", occupations, skills),
        ("skillSkillRelations", "originalSkillUri", "relatedSkillUri", skills, skills),
        ("broaderRelationsOccPillar", "conceptUri", "broaderUri", occupations | concepts["ISCOGroups"], concepts["ISCOGroups"] | occupations),
        ("broaderRelationsSkillPillar", "conceptUri", "broaderUri", skills | concepts["skillGroups"], concepts["skillGroups"] | skills),
    ):
        for location, row in rows(table, (left, right)):
            require(row[left] in source and row[right] in target, location)


if __name__ == "__main__":
    check()
