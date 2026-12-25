"""Stage 3 Lesson 63: character, word and subword tokens.

Bahar now uses character tokens: every letter is one token.
Word tokens use whole words, but new words become unknown.
Subword tokens split words into common pieces, so new words can still be built.
"""

from collections import Counter
import re

text = open("chat_data_v16.txt", "r", encoding="utf-8").read()

char_tokens = list(text)
word_tokens = re.findall(r"[A-Za-z]+|[0-9]+|[^\sA-Za-z0-9]", text)

print("Stage 3 subword tokenizer lesson")
print("Dataset characters:", len(text))
print("Character tokens:", len(char_tokens))
print("Character vocabulary:", len(set(char_tokens)))
print("Word tokens:", len(word_tokens))
print("Word vocabulary:", len(set(word_tokens)))

# Learn simple subword merges from word frequencies.
words = Counter(word_tokens)
# Start with characters plus an end marker.
vocab = {tuple(list(word) + ["</w>"]): count for word, count in words.items()}

merges = []
for step in range(80):
    pairs = Counter()
    for symbols, count in vocab.items():
        for first, second in zip(symbols, symbols[1:]):
            pairs[(first, second)] += count
    if not pairs:
        break
    best = pairs.most_common(1)[0][0]
    merges.append(best)
    new_vocab = {}
    for symbols, count in vocab.items():
        merged = []
        i = 0
        while i < len(symbols):
            if i < len(symbols) - 1 and (symbols[i], symbols[i + 1]) == best:
                merged.append(symbols[i] + symbols[i + 1])
                i += 2
            else:
                merged.append(symbols[i])
                i += 1
        new_vocab[tuple(merged)] = count
    vocab = new_vocab

subword_pieces = sorted({piece for symbols in vocab for piece in symbols})
print("Learned merges:", len(merges))
print("First merges:", merges[:10])
print("Subword vocabulary size:", len(subword_pieces))
print("Example subword pieces:", subword_pieces[:40])

def encode_word(word):
    symbols = list(word) + ["</w>"]
    for first, second in merges:
        merged = []
        i = 0
        while i < len(symbols):
            if i < len(symbols) - 1 and symbols[i] == first and symbols[i + 1] == second:
                merged.append(first + second)
                i += 2
            else:
                merged.append(symbols[i])
                i += 1
        symbols = merged
    return symbols

for word in ["capital", "France", "assistant", "unseenword", "generalisation"]:
    print(word, "character tokens:", len(word), "subword tokens:", encode_word(word))

print("Lesson: subwords are shorter than characters and can build new words from pieces.")
print("Next: train a small subword model and compare honestly with character Bahar v17.")
