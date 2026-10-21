from rdkit import Chem

known_ids = ["CNP0121998", "CNP0128888", "CNP0420869"]

# Build InChIKey -> identifier lookup from your original subset
lookup = {}
suppl_orig = Chem.SDMolSupplier("coconut_library/coconut_subset_100k.sdf")
for mol in suppl_orig:
    if mol is None:
        continue
    if mol.HasProp("identifier"):
        try:
            inchikey = Chem.MolToInchiKey(mol)
            lookup[inchikey] = mol.GetProp("identifier")
        except:
            continue

# Match the 118 hits against this lookup
suppl_hits = Chem.SDMolSupplier("query_results.sdf")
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

print(f"Matched: {len(matched)}, Unmatched: {unmatched}")
print("\nMatched identifiers:")
for m in matched:
    print(m)

print("\nKnown actives found in hits:")
for kid in known_ids:
    found = [m for m in matched if kid in m]
    print(f"{kid}: {found if found else 'NOT FOUND'}")