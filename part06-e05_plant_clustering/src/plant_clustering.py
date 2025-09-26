#!/usr/bin/env python3

import scipy
from sklearn.cluster import KMeans
import numpy as np
from sklearn.metrics import accuracy_score
from sklearn.datasets import load_iris
import matplotlib.pyplot as plt

def find_permutation(n_clusters, real_labels, labels):
    permutation=[]
    for i in range(n_clusters):
        idx = labels == i
        # Choose the most common label among data points in the cluster
        new_label=scipy.stats.mode(real_labels[idx])[0]
        permutation.append(new_label)
    return permutation

def plant_clustering():
    X, y = load_iris(return_X_y=True)
    num_labels = len(np.unique(y))

    # Create KMeans clustering
    model = KMeans(num_labels, random_state=0, n_init=10)
    model.fit(X)
    print(model.cluster_centers_)

    # Show clustering
    plt.scatter(X[:,0],X[:,1], c=model.labels_);
    plt.scatter(model.cluster_centers_[:,0], model.cluster_centers_[:,1], s=100, color="red"); # Show the centres
    # Correct labeling indices to match real label
    permutation = find_permutation(num_labels, y, model.labels_)
    new_labels = [ permutation[label] for label in model.labels_]

    # Get accuracy
    acc = accuracy_score(y,new_labels)
    print("Accuracy score is", acc)
    return acc

def main():
    print(plant_clustering())

if __name__ == "__main__":
    main()
