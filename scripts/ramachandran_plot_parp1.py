from Bio.PDB import PDBParser
import matplotlib.pyplot as plt

parser = PDBParser(QUIET=True)
structure = parser.get_structure("7KK3", "7KK3_clean.pdb")

phi_psi = []
for model in structure:
    for chain in model:
        chain.atom_to_internal_coordinates()
        for residue in chain:
            if residue.internal_coord:
                phi = residue.internal_coord.get_angle("phi")
                psi = residue.internal_coord.get_angle("psi")
                if phi is not None and psi is not None:
                    phi_psi.append((phi, psi))

if phi_psi:
    phis, psis = zip(*phi_psi)
    plt.figure(figsize=(8, 8))
    plt.scatter(phis, psis, s=5, alpha=0.5)
    plt.xlabel("Phi")
    plt.ylabel("Psi")
    plt.title("Ramachandran Plot - 7KK3")
    plt.xlim(-180, 180)
    plt.ylim(-180, 180)
    plt.axhline(0, color='gray', linewidth=0.5)
    plt.axvline(0, color='gray', linewidth=0.5)
    plt.savefig("ramachandran_7KK3.png", dpi=150)
    print(f"Saved ramachandran_7KK3.png with {len(phi_psi)} residues plotted")
else:
    print("No phi/psi angles could be calculated")