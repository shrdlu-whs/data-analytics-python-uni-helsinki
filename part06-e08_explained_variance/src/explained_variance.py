#!/usr/bin/env python3
import pandas as pd
import numpy as np
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

def explained_variance():
    data = pd.read_csv("src/data.tsv", delimiter="\t")
    feature_variance = data.var(axis=0)
    pca = PCA(n_components=10)
    pca.fit(data)
    explained_variance = pca.explained_variance_
    return feature_variance.values, explained_variance

def main():
    v, ev = explained_variance()
    print("The variances are:", " ".join(f"{val:.3f}" for val in v))
    print("The explained variances after PCA are:", " ".join(f"{val:.3f}" for val in ev))

    # Plot cumulative explained variance per feature
    plt.plot(np.arange(1,11), np.cumsum(ev))
    plt.show()
if __name__ == "__main__":
    main()
