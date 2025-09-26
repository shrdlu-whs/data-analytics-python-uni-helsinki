#!/usr/bin/env python3

from collections import Counter
import urllib.request
from lxml import etree

import numpy as np

from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import cross_val_score
from sklearn import model_selection

alphabet = "abcdefghijklmnopqrstuvwxyzäö-"
alphabet_set = set(alphabet)

# Returns a list of Finnish words
def load_finnish():
    finnish_url="https://www.cs.helsinki.fi/u/jttoivon/dap/data/kotus-sanalista_v1/kotus-sanalista_v1.xml"
    filename="src/kotus-sanalista_v1.xml"
    load_from_net=False
    if load_from_net:
        with urllib.request.urlopen(finnish_url) as data:
            lines=[]
            for line in data:
                lines.append(line.decode('utf-8'))
        doc="".join(lines)
    else:
        with open(filename, "rb") as data:
            doc=data.read()
    tree = etree.XML(doc)
    s_elements = tree.xpath('/kotus-sanalista/st/s')
    return list(map(lambda s: s.text, s_elements))

def load_english():
    with open("src/words", encoding="utf-8") as data:
        lines=map(lambda s: s.rstrip(), data.readlines())
    return lines

def get_features(a):

    # Map each character to an index
    char_to_index = {char: idx for idx, char in enumerate(alphabet)}
    
    # Initialize the feature matrix
    n = len(a)
    feature_matrix = np.zeros((n, len(alphabet)), dtype=int)

    # Fill in the matrix
    for i, word in enumerate(a):
        for char in word.lower():
            if char in char_to_index:
                feature_matrix[i, char_to_index[char]] += 1

    return feature_matrix

def contains_valid_chars(s):
    return all(char in alphabet for char in s.lower())

def get_features_and_labels():
    finnish = load_finnish()
    english = load_english()

    # Process finnish words
    finnish = np.char.lower(finnish)
    finnish = np.array([s for s in finnish if contains_valid_chars(s)])

    # Process english words
    english = [word for word in english if word and not word[0].isupper()]
    english = np.char.lower(english)
    english = np.array([s for s in english if contains_valid_chars(s)])

    finnish_features = get_features(finnish)
    english_features = get_features(english)

    X = np.vstack((finnish_features, english_features))
    y = np.concatenate((np.zeros(len(finnish_features)), np.ones(len(english_features))))
    return X, y


def word_classification():
    return []


def main():
    words = np.array(["apple", "banana", "määrä", "öööö", "co-op"])
    print(get_features(words))
    print(contains_valid_chars(words[0]))
    print(get_features_and_labels())
    print("Accuracy scores are:", word_classification())

if __name__ == "__main__":
    main()
