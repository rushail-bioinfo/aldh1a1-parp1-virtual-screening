import re

files = ["known_active1_out.pdbqt", "known_active2_out.pdbqt", "known_active3_out.pdbqt"]

print(f"{'File':<30}{'Best Affinity (kcal/mol)'}")
for f in files:
    with open(f, "r") as file:
        content = file.read()
    match = re.search(r"REMARK VINA RESULT:\s+(-?\d+\.?\d*)", content)
    if match:
        print(f"{f:<30}{match.group(1)}")
    else:
        print(f"{f:<30}NOT FOUND")