import csv

SUGAR_ALIASES = {"dextrose", "maltose", "corn syrup", "invert sugar", "jaggery"}

def parse_ingredients(raw: str) -> list[str]:
    return [item.strip().lower() for item in raw.split(",") if item.strip()]

def flag_snack(row: dict) -> list[str]:
    flags = []
    if float(row["sugar_g"]) > 10:
        flags.append("high_sugar")
    if float(row["sodium_mg"]) > 400:
        flags.append("high_sodium")
    if any(alias in parse_ingredients(row["ingredients"]) for alias in SUGAR_ALIASES):
        flags.append("hidden_sugar_alias")
    return flags

def audit_csv(path: str) -> list[dict]:
    results = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            row["flags"] = ", ".join(flag_snack(row)) or "clean"
            results.append(row)
    return results

if __name__ == "__main__":
    for r in audit_csv("data/sample_snacks.csv"):
        print(f"{r['product']}: {r['flags']}")
