from rdkit import Chem

suppl = Chem.SDMolSupplier("known_actives.sdf")
for i, mol in enumerate(suppl, 1):
    if mol is None:
        continue
    ident = mol.GetProp("identifier") if mol.HasProp("identifier") else "N/A"
    print(f"known_active{i}: {ident}")