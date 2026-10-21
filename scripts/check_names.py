from rdkit import Chem

suppl = Chem.SDMolSupplier("coconut_library/coconut_filtered.sdf")
count = 0
for mol in suppl:
    if mol is None:
        continue
    if mol.HasProp("_Name"):
        print(mol.GetProp("_Name"))
    else:
        print("No _Name property")
    count += 1
    if count >= 5:
        break

# Also print all available property names for the first molecule
suppl2 = Chem.SDMolSupplier("coconut_library/coconut_filtered.sdf")
first_mol = next(iter(suppl2))
if first_mol is not None:
    print("\nAvailable properties:", list(first_mol.GetPropNames()))