import pandas as pd
from pathfold.scoring.ml_scoring import PathFoldMLScorer

# Load feature table
# expected columns: confidence, bsa, energy, clash, consistency, pathway, dockq

df = pd.read_csv("results/features.tsv", sep="\t")

features = df.drop(columns=["dockq"]).to_dict(orient="records")
targets = df["dockq"].values

model = PathFoldMLScorer()
model.fit(features, targets)

weights = model.get_weights()
print("Learned weights:")
for k, v in weights.items():
    print(k, v)
