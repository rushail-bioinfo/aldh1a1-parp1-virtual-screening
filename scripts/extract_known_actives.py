from rdkit import Chem

known_ids = ["CNP0121998", "CNP0128888", "CNP0420869"]

suppl = Chem.SDMolSupplier("coconut_library/coconut_subset_100k.sdf")
writer = Chem.SDWriter("known_actives.sdf")

found = []
for mol in suppl:
    if mol is None:
        continue
    if mol.HasProp("identifier"):
        identifier = mol.GetProp("identifier")
        # Take the first variant found for each compound (e.g., .1 suffix)
        for kid in known_ids:
            if identifier.startswith(kid) and kid not in [f.split(".")[0] for f in found]:
                writer.write(mol)
                found.append(identifier)
                break

writer.close()
print(f"Extracted {len(found)} compounds: {found}")