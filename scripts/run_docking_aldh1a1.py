import subprocess
import os

vina_path = r"D:\vina\vina.exe.exe"
config = "config_aldh1a1.txt"
ligand_folder = "."
output_folder = "docking_results"

os.makedirs(output_folder, exist_ok=True)

ligand_files = [f for f in os.listdir(ligand_folder) if f.startswith("aldh1a1_ligands") and f.endswith(".pdbqt") and "_out" not in f]

print(f"Found {len(ligand_files)} ligands to dock")

for i, ligand in enumerate(ligand_files, 1):
    out_name = os.path.join(output_folder, ligand.replace(".pdbqt", "_out.pdbqt"))
    print(f"[{i}/{len(ligand_files)}] Docking {ligand}...")
    subprocess.run([vina_path, "--config", config, "--ligand", ligand, "--out", out_name])

print("All docking runs complete.")