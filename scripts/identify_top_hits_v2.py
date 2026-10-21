from rdkit import Chem

top_numbers = [86, 43, 49, 8, 132, 44, 92, 75, 50, 11, 74, 70, 147, 46, 124, 141, 69, 148, 37, 73]

# Build lookup from original COCONUT subset
lookup = {}
suppl_orig = Chem.SDMolSupplier("coconut_library/coconut_subset_100k.sdf")
for mol in suppl_orig:
    if mol is None:
        continue
    if mol.HasProp("identifier"):
        try:
            inchikey = Chem.MolToInchiKey(mol)
            skeleton = inchikey.split("-")[0]
            lookup[skeleton] = mol.GetProp("identifier")
        except:
            continue

print(f"Lookup built: {len(lookup)} entries\n")

# Read the ORIGINAL pharmacophore hits file (same order obabel used for splitting)
suppl_hits = Chem.SDMolSupplier("pharmacophore_hits_150.sdf.sdf")

index_to_id = {}
for i, mol in enumerate(suppl_hits, 1):  # 1-based, matches obabel -m numbering
    if mol is None:
        continue
    try:
        inchikey = Chem.MolToInchiKey(mol)
        skeleton = inchikey.split("-")[0]
        identifier = lookup.get(skeleton, "NOT FOUND")
        index_to_id[i] = identifier
    except:
        index_to_id[i] = "ERROR"

print(f"{'Ligand #':<12}{'COCONUT ID'}")
for num in top_numbers:
    identifier = index_to_id.get(num, "INDEX NOT FOUND")
    print(f"ligands{num:<8}{identifier}")