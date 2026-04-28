import pandas as pd
from AssemPath.scoring.ml_scoring import AssemPathMLScorer

# Load feature table
# expected columns: confidence, bsa, energy, clash, consistency, pathway, dockq

df = pd.read_csv("results/features.tsv", sep="\t")

features = df.drop(columns=["dockq"]).to_dict(orient="records")
targets = df["dockq"].values

model = AssemPathMLScorer()
model.fit(features, targets)

weights = model.get_weights()
print("Learned weights:")
for k, v in weights.items():
    print(k, v)
