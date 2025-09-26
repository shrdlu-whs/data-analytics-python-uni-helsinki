#!/usr/bin/env python3

def word_frequencies(filename):
    ### Creates a dictionary with word counts for all words in file ###
    word_count = {}
    with open(filename, 'r') as f:
        for line in f:
            words = [s.strip("""!"#$%&'()*,-./:;?@[]_""") for s in line.strip().split()]
            for word in words:
                word_count[word] = word_count.setdefault(word, 0)+1
    return word_count
def main():
    word_frequencies("src/alice.txt")

if __name__ == "__main__":
    main()
