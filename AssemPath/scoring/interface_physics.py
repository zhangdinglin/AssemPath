import os
import re
import subprocess
from pathlib import Path


def run_command(cmd, cwd=None):
    result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return result.stdout + "\n" + result.stderr


def compute_sasa_with_freesasa(pdb_file, freesasa_bin="freesasa"):
    output = run_command([freesasa_bin, pdb_file])
    match = re.search(r"Total:\s+([0-9.]+)", output)
    if match:
        return float(match.group(1))
    return None


def compute_buried_surface_area(complex_pdb, chain_pdbs, freesasa_bin="freesasa"):
    complex_sasa = compute_sasa_with_freesasa(complex_pdb, freesasa_bin)
    chain_sasas = [compute_sasa_with_freesasa(p, freesasa_bin) for p in chain_pdbs]
    if complex_sasa is None or any(x is None for x in chain_sasas):
        return None
    return (sum(chain_sasas) - complex_sasa) / 2.0


def run_external_energy(model_pdb, command_template, workdir=None):
    """
    Generic external energy wrapper.

    command_template example:
        "external_tool --command AnalyseComplex --pdb {model}"

    This function is intentionally generic because different labs install
    energy engines in different ways.
    """
    cmd = command_template.format(model=model_pdb)
    output = run_command(cmd.split(), cwd=workdir)
    return output


def parse_interaction_energy_from_text(text):
    patterns = [
        r"Interaction\s+Energy\s*[:=]?\s*([-0-9.]+)",
        r"interface_delta[_ ]?X\s*[:=]?\s*([-0-9.]+)",
        r"dG\s*[:=]?\s*([-0-9.]+)",
    ]
    for pattern in patterns:
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            return float(match.group(1))
    return None


def compute_external_interface_energy(model_pdb, command_template, workdir=None):
    text = run_external_energy(model_pdb, command_template, workdir)
    return parse_interaction_energy_from_text(text)
