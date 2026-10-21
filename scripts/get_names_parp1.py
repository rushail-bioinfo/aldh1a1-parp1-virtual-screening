from rdkit import Chem

top_ids = [
    "CNP0370531.1", "CNP0193235.0", "CNP0227550.1", "CNP0393827.1",
    "CNP0434269.0", "CNP0204479.0", "CNP0264033.1", "CNP0404613.4",
    "CNP0283813.0", "CNP0392129.1", "CNP0594242.0", "CNP0516758.1"
]

suppl = Chem.SDMolSupplier("../ALDH1A1_screening/coconut_library/coconut_subset_100k.sdf")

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