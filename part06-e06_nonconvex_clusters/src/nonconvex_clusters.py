#!/usr/bin/env python3

import scipy
from scipy.stats import mode
import pandas as pd
import numpy as np
from sklearn.cluster import DBSCAN
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

def find_permutation(n_clusters, real_labels, cluster_labels):
    permutation = []
    for i in range(n_clusters):
        idx = cluster_labels == i  # ignore -1 (outliers)
        most_common = mode(real_labels[idx], keepdims=True).mode[0]
        permutation.append(most_common)
    return permutation

def nonconvex_clusters():
    eps_values = np.arange(0.05, 0.2, 0.05)
    data = pd.read_csv("src/data.tsv", delimiter="\t")
    X = data[["X1", "X2"]]
    y = data["y"].values  # flatten to array
    num_clusters = len(np.unique(y))

    columns = ['eps', 'Score', 'Clusters', 'Outliers']
    result = pd.DataFrame(columns=columns)

    for eps in eps_values:
        model = DBSCAN(eps=eps)
        model.fit(X)

        labels = model.labels_
        outliers = np.sum(labels == -1)
        num_clusters_pred = len(set(labels)) - (1 if -1 in labels else 0)

        #plt.scatter(X["X1"], X["X2"], c=labels)
        #plt.title(f'DBSCAN Clustering (eps={eps})')
        #plt.show()

        if num_clusters_pred == num_clusters:
            mask = labels != -1
            permutation = find_permutation(num_clusters, y[mask], labels[mask])
            new_labels = [permutation[label] for label in labels[mask]]
            acc = accuracy_score(y[mask], new_labels)
        else:
            acc = np.nan

        row = {'eps': eps, 'Score': acc, 'Clusters': num_clusters_pred, 'Outliers': outliers}
        result = pd.concat([result, pd.DataFrame([row])], ignore_index=True)

    result = result.astype({
        'eps': float,
        'Score': float,
        'Clusters': float,
        'Outliers': float
    })
    return result

def main():
    print(nonconvex_clusters())

if __name__ == "__main__":
    main()
