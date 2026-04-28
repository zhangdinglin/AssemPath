import numpy as np
from sklearn.linear_model import Ridge

class AssemPathMLScorer:
    def __init__(self):
        self.model = Ridge(alpha=1.0)
        self.trained = False

    def featurize(self, feature_dicts):
        keys = sorted(feature_dicts[0].keys())
        X = []
        for f in feature_dicts:
            row = [f.get(k, 0) for k in keys]
            X.append(row)
        return np.array(X), keys

    def fit(self, feature_dicts, targets):
        X, keys = self.featurize(feature_dicts)
        y = np.array(targets)
        self.model.fit(X, y)
        self.keys = keys
        self.trained = True

    def predict(self, feature_dicts):
        if not self.trained:
            raise RuntimeError("Model not trained")
        X = []
        for f in feature_dicts:
            row = [f.get(k, 0) for k in self.keys]
            X.append(row)
        X = np.array(X)
        return self.model.predict(X)

    def get_weights(self):
        return dict(zip(self.keys, self.model.coef_))
