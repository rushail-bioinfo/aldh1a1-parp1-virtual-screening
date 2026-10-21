from rdkit import Chem
from rdkit.Chem import AllChem, DataStructs
import random

known_ids = ["CNP0121998", "CNP0128888", "CNP0420869"]

suppl = Chem.SDMolSupplier("coconut_library/coconut_filtered.sdf")
all_mols = []
known_mols = []

for mol in suppl:
    if mol is None:
        continue
    identifier = mol.GetProp("identifier") if mol.HasProp("identifier") else ""
    is_known = any(kid in identifier for kid in known_ids)
    if is_known:
        known_mols.append(mol)
    else:
        all_mols.append(mol)

# Generate fingerprints for known actives
known_fps = [AllChem.GetMorganFingerprintAsBitVect(m, 2, 2048) for m in known_mols]

# Score all other molecules by max similarity to any known active
scored = []
for mol in all_mols:
    fp = AllChem.GetMorganFingerprintAsBitVect(mol, 2, 2048)
    max_sim = max(DataStructs.TanimotoSimilarity(fp, kfp) for kfp in known_fps)
    scored.append((max_sim, mol))

scored.sort(key=lambda x: x[0], reverse=True)

# Take top 30,000 most similar to known actives
similar_set = [m for _, m in scored[:30000]]

# Random sample the rest, excluding what's already selected
remaining = [m for _, m in scored[30000:]]
random.seed(42)
random_set = random.sample(remaining, 70000 - len(known_mols))

final_set = known_mols + similar_set + random_set

writer = Chem.SDWriter("coconut_library/coconut_subset_100k.sdf")
for mol in final_set:
    writer.write(mol)
writer.close()

print(f"Wrote {len(final_set)} molecules: {len(known_mols)} known actives, {len(similar_set)} similar compounds, {len(random_set)} random")