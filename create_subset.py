from rdkit import Chem

known_ids = ["CNP0121998", "CNP0128888", "CNP0420869"]

suppl = Chem.SDMolSupplier("coconut_library/coconut_subset_random_100k.sdf")
found = []
for mol in suppl:
    if mol is None:
        continue
    if mol.HasProp("identifier"):
        identifier = mol.GetProp("identifier")
        for kid in known_ids:
            if kid in identifier:
                found.append(identifier)

print("Known actives present in the 100K subset:", found)