import matplotlib.pyplot as plt

labels = [
    "confidence",
    "confidence+energy",
    "confidence+BSA",
    "confidence+BSA+clash",
    "full AssemPath"
]

scores = [0.45, 0.52, 0.55, 0.60, 0.68]  # placeholder

plt.figure()
plt.bar(labels, scores)
plt.xticks(rotation=30)
plt.ylabel("Success rate")
plt.title("Scoring ablation study")

plt.savefig("results/figures/scoring_ablation.png", dpi=300)
