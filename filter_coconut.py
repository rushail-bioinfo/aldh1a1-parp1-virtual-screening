from rdkit import Chem
from rdkit.Chem import Descriptors, FilterCatalog
from rdkit.Chem.FilterCatalog import FilterCatalogParams

params = FilterCatalogParams()
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS)
catalog = FilterCatalog.FilterCatalog(params)

def passes_lipinski(mol):
    mw = Descriptors.MolWt(mol)
    logp = Descriptors.MolLogP(mol)
    hbd = Descriptors.NumHDonors(mol)
    hba = Descriptors.NumHAcceptors(mol)
    violations = 0
    if mw > 500: violations += 1
    if logp > 5: violations += 1
    if hbd > 5: violations += 1
    if hba > 10: violations += 1
    return violations <= 1

def passes_pains(mol):
    return not catalog.HasMatch(mol)

input_file = "coconut_library/coconut_sdf_2d-08-2026.sdf"
output_file = "coconut_library/coconut_filtered.sdf"

suppl = Chem.SDMolSupplier(input_file)
writer = Chem.SDWriter(output_file)

total = 0
passed = 0

for mol in suppl:
    total += 1
    if mol is None:
        continue
    if passes_lipinski(mol) and passes_pains(mol):
        writer.write(mol)
        passed += 1
    if total % 50000 == 0:
        print(f"Processed {total} molecules, {passed} passed so far")

writer.close()
print(f"\nFinal: {passed} out of {total} molecules passed filtering")