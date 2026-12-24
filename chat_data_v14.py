import random

examples = []

def add(question, answer):
    examples.append((question, answer))

# Start from dataset v13: balanced, shuffled, protection contrasts.
with open("chat_data_v13.txt", "r", encoding="utf-8") as file:
    old_text = file.read()

for block in old_text.strip().split("\n\n"):
    lines = block.strip().split("\n")
    if len(lines) >= 2 and lines[0].startswith("User: ") and lines[1].startswith("Assistant: "):
        add(lines[0][6:], lines[1][11:])

# Fix weak new answers with contrasts.
topics = [
    ("What is the capital of Italy?", "The capital of Italy is Rome."),
    ("what is the capital of italy?", "The capital of Italy is Rome."),
    ("Is Dublin the capital of Italy?", "No. Dublin is the capital of Ireland. Rome is the capital of Italy."),
    ("How can I improve my English?", "Practise a little every day: listen, speak, read and write simple sentences."),
    ("how can i improve my english?", "Practise a little every day: listen, speak, read and write simple sentences."),
    ("What does honest mean?", "Honest means telling the truth and not cheating."),
    ("what does honest mean?", "Honest means telling the truth and not cheating."),
    ("what is the capital of spain?", "The capital of Spain is Madrid."),
    ("What is the capital of Spain?", "The capital of Spain is Madrid."),
    ("How many hours are in a day?", "There are twenty four hours in a day."),
    ("how many hours are in a day?", "There are twenty four hours in a day."),
    ("How many months are in a year?", "There are twelve months in a year."),
]
for question, answer in topics:
    add(question, answer)

# Keep v14 fixes and broader general topics.
general = [
    ("What is the internet?", "The internet is a network that connects computers around the world."),
    ("What is a website?", "A website is a set of pages on the internet that people open in a browser."),
    ("what is the largest ocean?", "The Pacific Ocean is the largest ocean on Earth."),
    ("What is a forest?", "A forest is land with many trees growing close together."),
    ("Why is exercise good?", "Exercise helps the body stay strong and healthy."),
    ("What is a market?", "A market is a place where people buy and sell things."),
    ("How can I remember words?", "Use new words in sentences and practise them often."),
    ("What is a bridge?", "A bridge is a structure that helps people cross over water or roads."),
    ("What can Bahar do?", "Bahar can answer simple questions and help with learning. It may still make mistakes."),
    ("Is Bahar like ChatGPT?", "Bahar has the same goal, a general AI assistant, but it is much smaller and still learning."),
    ("Can you help me learn?", "Yes. We can learn step by step with small examples."),
]
for question, answer in general:
    add(question, answer)

# Remove exact duplicates, then shuffle with a fixed seed.
unique_examples = []
seen = set()
for question, answer in examples:
    key = (question, answer)
    if key not in seen:
        seen.add(key)
        unique_examples.append((question, answer))

random.seed(52)
random.shuffle(unique_examples)

maths_words = ["plus", "minus", "times", "equals"]
maths_count = sum(
    1 for question, answer in unique_examples
    if any(word in question.lower() or word in answer.lower() for word in maths_words)
)
france_count = sum(1 for question, answer in unique_examples if "france" in question.lower() or "paris" in answer.lower())
lowercase_france_count = sum(1 for question, answer in unique_examples if "france" in question and question == question.lower())
mercury_count = sum(1 for question, answer in unique_examples if "mercury" in question.lower() or "mercury" in answer.lower())
python_count = sum(1 for question, answer in unique_examples if "python" in question.lower() or "python" in answer.lower())

with open("chat_data_v14.txt", "w", encoding="utf-8") as file:
    for question, answer in unique_examples:
        file.write(f"User: {question}\n")
        file.write(f"Assistant: {answer}\n\n")

text = open("chat_data_v14.txt", "r", encoding="utf-8").read()
print("Stage 2 dataset v14 created: chat_data_v14.txt")
print("Target: fix Italy, English, honest, lowercase Spain and hours, keep v14 fixes.")
print("Examples:", len(unique_examples))
print("Characters:", len(text))
print("Vocabulary size:", len(set(text)))
print("Maths examples:", maths_count)
print(f"Maths percentage: {maths_count / len(unique_examples) * 100:.1f}%")
print("France/Paris examples:", france_count)
print("Lowercase France examples:", lowercase_france_count)
print("Mercury examples:", mercury_count)
print("Python examples:", python_count)
maker_count = sum(1 for question, answer in unique_examples if "ahmad" in answer.lower())
days_count = sum(1 for question, answer in unique_examples if "seven days" in answer.lower())
print("Maker examples:", maker_count)
print("Seven days examples:", days_count)
identity_count = sum(1 for question, answer in unique_examples if "not a human" in answer.lower())
print("Not a human examples:", identity_count)
print("Dataset v13 had 522 examples. Dataset v14 adds weak-answer contrasts and broader general topics.")
print("Dataset v14 is shuffled, so training and validation both contain mixed topics.")
