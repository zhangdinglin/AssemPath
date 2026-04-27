import subprocess
import re

# Compute solvent accessible surface area using FreeSASA

def compute_sasa(pdb_file):
    cmd = ["freesasa", pdb_file]
    result = subprocess.run(cmd, capture_output=True, text=True)

    # parse total SASA
    m = re.search(r"Total:\s+([0-9.]+)", result.stdout)
    if m:
        return float(m.group(1))
    return None


def compute_buried_area(complex_pdb, chainA_pdb, chainB_pdb):
    sasa_complex = compute_sasa(complex_pdb)
    sasa_A = compute_sasa(chainA_pdb)
    sasa_B = compute_sasa(chainB_pdb)

    if None in (sasa_complex, sasa_A, sasa_B):
        return None

    # buried surface area formula
    return (sasa_A + sasa_B - sasa_complex) / 2
