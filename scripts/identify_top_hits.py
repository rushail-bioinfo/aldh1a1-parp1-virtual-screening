from rdkit import Chem

# Your top compound numbers from the ranking
top_numbers = [86, 43, 49, 8, 132, 44, 92, 75, 50, 11, 74, 70, 147, 46, 124, 141, 69, 148, 37, 73]

# Build lookup from your original subset
lookup = {}
suppl_orig = Chem.SDMolSupplier("coconut_library/coconut_subset_random_100k.sdf")
for mol in suppl_orig:
    if mol is None:
        continue
    if mol.HasProp("identifier"):
        try:
            inchikey = Chem.MolToInchiKey(mol)
            lookup[inchikey] = mol.GetProp("identifier")
        except:
            continue

# Match each top hit ligand file to its identifier
for num in top_numbers:
    ligand_file = f"aldh1a1_ligands{num}.pdbqt"
    try:
        mol = next(Chem.SDMolSupplier(ligand_file.replace(".pdbqt", ".sdf")))
    except:
        # PDBQT can't be read directly by RDKit easily, so convert on the fly isn't simple here
        print(f"ligands{num}: (need PDBQT->SDF conversion to identify)")
        continues