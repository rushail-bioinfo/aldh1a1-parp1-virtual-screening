import os
import re

results_folder = "docking_results"
results = []

for filename in os.listdir(results_folder):
    if filename.endswith("_out.pdbqt"):
        filepath = os.path.join(results_folder, filename)
        with open(filepath, "r") as f:
            content = f.read()
        # Find the best (first) affinity score
        match = re.search(r"REMARK VINA RESULT:\s+(-?\d+\.?\d*)", content)
        if match:
            best_score = float(match.group(1))
            compound_name = filename.replace("_out.pdbqt", "")
            results.append((compound_name, best_score))

# Sort by best (most negative) affinity
results.sort(key=lambda x: x[1])

print(f"Total docked compounds: {len(results)}\n")
print("Top 20 hits (strongest predicted binding):")
print(f"{'Compound':<25}{'Affinity (kcal/mol)'}")
for name, score in results[:20]:
    print(f"{name:<25}{score}")

# Save full ranked list to a file
with open("aldh1a1_ranked_results.txt", "w") as f:
    f.write(f"{'Compound':<25}{'Affinity (kcal/mol)'}\n")
    for name, score in results:
        f.write(f"{name:<25}{score}\n")

print("\nFull ranked list saved to aldh1a1_ranked_results.txt")