from rdkit import Chem

# Build InChIKey -> identifier lookup from your original COCONUT subset
lookup = {}
suppl_orig = Chem.SDMolSupplier("../ALDH1A1_screening/coconut_library/coconut_subset_100k.sdf")
for mol in suppl_orig:
    if mol is None:
        continue
    if mol.HasProp("identifier"):
        try:
            inchikey = Chem.MolToInchiKey(mol)
            lookup[inchikey] = mol.GetProp("identifier")
        except:
            continue

print(f"Lookup built with {len(lookup)} entries")

# Match the PARP1 hits against this lookup
suppl_hits = Chem.SDMolSupplier("query_results")
matched = []
unmatched = 0
for mol in suppl_hits:
    if mol is None:
        continue
    try:
        inchikey = Chem.MolToInchiKey(mol)
        if inchikey in lookup:
            matched.append(lookup[inchikey])
        else:
            unmatched += 1
    except:
        unmatched += 1

print(f"\nMatched: {len(matched)}, Unmatched: {unmatched}")
print("\nMatched identifiers:")
for m in matched:
    print(m)