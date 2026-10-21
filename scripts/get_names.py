from rdkit import Chem

top_ids = [
    "CNP0251421.2", "CNP0337215.2", "CNP0339683.2", "CNP0405140.0",
    "CNP0211220.0", "CNP0146182.4", "CNP0269099.1", "CNP0342219.1",
    "CNP0410356.1", "CNP0271430.3", "CNP0478620.1", "CNP0167206.2",
    "CNP0136835.4", "CNP0534942.0", "CNP0455283.0", "CNP0104908.0",
    "CNP0080985.1", "CNP0434269.0"
]

suppl = Chem.SDMolSupplier("coconut_library/coconut_subset_100k.sdf")

found = {}
for mol in suppl:
    if mol is None:
        continue
    if mol.HasProp("identifier"):
        ident = mol.GetProp("identifier")
        if ident in top_ids:
            name = mol.GetProp("name") if mol.HasProp("name") else "N/A"
            iupac = mol.GetProp("iupac_name") if mol.HasProp("iupac_name") else "N/A"
            found[ident] = (name, iupac)

print(f"{'COCONUT ID':<18}{'Name':<40}{'IUPAC Name'}")
for ident in top_ids:
    name, iupac = found.get(ident, ("NOT FOUND", "NOT FOUND"))
    print(f"{ident:<18}{name:<40}{iupac}")