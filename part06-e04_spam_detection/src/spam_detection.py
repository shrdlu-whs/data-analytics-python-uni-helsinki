#!/usr/bin/env python3
import gzip
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

def spam_detection(random_state=0, fraction=1.0):
    # Helper function to read fraction of lines from a gzip file
    def read_lines(filename, fraction):
        with gzip.open(filename, 'rt', encoding='utf-8') as f:
            lines = f.readlines()
            cutoff = int(fraction * len(lines))
            return lines[:cutoff]

    # Load and slice the datasets
    ham_emails = read_lines('src/ham.txt.gz', fraction)
    spam_emails = read_lines('src/spam.txt.gz', fraction)

    # Combine datasets and create labels
    all_emails = ham_emails + spam_emails
    labels = [0] * len(ham_emails) + [1] * len(spam_emails)

    # Create feature matrix
    vectorizer = CountVectorizer()
    features = vectorizer.fit_transform(all_emails)

    # Split into training and test sets
    X_train, X_test, y_train, y_test = train_test_split(
        features, labels, test_size=0.25, random_state=random_state
    )

    # Train classifier
    model = MultinomialNB()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    # Evaluate
    accuracy = accuracy_score(y_test, y_pred)
    test_size = len(y_test)
    misclassified = sum(y_test[i] != y_pred[i] for i in range(test_size))

    return accuracy, test_size, misclassified

def main():
    accuracy, total, misclassified = spam_detection()
    print("Accuracy score:", accuracy)
    print(f"{misclassified} messages miclassified out of {total}")

if __name__ == "__main__":
    main()
