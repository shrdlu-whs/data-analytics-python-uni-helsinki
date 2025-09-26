#!/usr/bin/env python3

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn import metrics

def plant_classification():
    X, y = load_iris(return_X_y=True)
    print(X[0])
    print(y[0])

    X_train, X_test, y_train, y_test = train_test_split(X,y, random_state=0, train_size=0.8)
    model = GaussianNB()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    acc = metrics.accuracy_score(y_test,y_pred)
    print("Accuracy score is", acc)
    return acc

def main():
    print(f"Accuracy is {plant_classification()}")

if __name__ == "__main__":
    main()
