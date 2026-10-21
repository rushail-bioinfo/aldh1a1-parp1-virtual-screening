from rdkit import Chem

target_ids = [
    "CNP0534942.0", "CNP0339683.2", "CNP0269099.1", "CNP0434269.0",
    "CNP0370531.1", "CNP0227550.1", "CNP0404613.4"
]

suppl = Chem.SDMolSupplier("coconut_library/coconut_subset_100k.sdf")

found = {}
for mol in suppl:
    if mol is None:
        continue
    if mol.HasProp("identifier"):
        ident = mol.GetProp("identifier")
        if ident in target_ids:
            smiles = Chem.MolToSmiles(mol)
            name = mol.GetProp("name") if mol.HasProp("name") else "N/A"
            found[ident] = (name, smiles)

print(f"{'COCONUT ID':<18}{'Name':<25}{'SMILES'}")
for ident in target_ids:
    name, smiles = found.get(ident, ("NOT FOUND", ""))
    print(f"{ident:<18}{name:<25}{smiles}")