from rdkit import Chem

top_numbers = [2, 3, 85, 45, 87, 57, 6, 7, 9, 8, 46, 66, 92, 80, 33, 23, 32, 88, 81, 82]

# Build lookup from original COCONUT subset (path goes up to ALDH1A1_screening folder)
lookup = {}
suppl_orig = Chem.SDMolSupplier("../ALDH1A1_screening/coconut_library/coconut_subset_100k.sdf")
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

# Match directly against the original PARP1 pharmacophore hits file (preserves order used by obabel -m)
suppl_hits = Chem.SDMolSupplier("query_results.sdf.sdf")

index_to_id = {}
for i, mol in enumerate(suppl_hits, 1):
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