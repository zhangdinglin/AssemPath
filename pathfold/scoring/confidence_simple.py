import numpy as np

def extract_confidence_from_pdb(pdb_file):
    values = []
    with open(pdb_file) as f:
        for line in f:
            if len(line) > 60:
                try:
                    val = float(line[60:66])
                    values.append(val)
                except:
                    pass
    if not values:
        return None
    return np.mean(values) / 100.0
