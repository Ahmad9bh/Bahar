import random

examples = []

def add(question, answer):
    examples.append((question, answer))

# Start from dataset v12: balanced, shuffled, contrasts and broader topics.
with open("chat_data_v12.txt", "r", encoding="utf-8") as file:
    old_text = file.read()

for block in old_text.strip().split("\n\n"):
    lines = block.strip().split("\n")
    if len(lines) >= 2 and lines[0].startswith("User: ") and lines[1].startswith("Assistant: "):
        add(lines[0][6:], lines[1][11:])

# Protect weak answers with contrasts.
topics = [
    ("What is the capital of Japan?", "The capital of Japan is Tokyo."),
    ("what is the capital of japan?", "The capital of Japan is Tokyo."),
    ("Is Helsinki the capital of Japan?", "No. Helsinki is the capital of Finland. Tokyo is the capital of Japan."),
    ("What is the capital of Egypt?", "The capital of Egypt is Cairo."),
    ("what is the capital of egypt?", "The capital of Egypt is Cairo."),
    ("Is Beijing the capital of Egypt?", "No. Beijing is the capital of China. Cairo is the capital of Egypt."),
    ("How many days are in a week?", "There are seven days in a week."),
    ("how many days are in a week?", "There are seven days in a week."),
    ("What is the capital of Canada?", "The capital of Canada is Ottawa."),
    ("What is gravity?", "Gravity is a force that pulls objects toward each other."),
    ("What is a website?", "A website is a set of pages on the internet that people open in a browser."),
    ("Why is water important?", "Water is important because your body needs it to live."),
    ("What is the internet?", "The internet is a network that connects computers around the world."),
    ("How many hours are in a day?", "There are twenty four hours in a day."),
    ("how many hours are in a day?", "There are twenty four hours in a day."),
]
for question, answer in topics:
    add(question, answer)

# Keep v13 fixes and broader general topics.
general = [
    ("What is the capital of Italy?", "The capital of Italy is Rome."),
    ("How can I improve my English?", "Practise a little every day: listen, speak, read and write simple sentences."),
    ("what is the capital of spain?", "The capital of Spain is Madrid."),
    ("what is the largest ocean?", "The Pacific Ocean is the largest ocean on Earth."),
    ("What is a desert?", "A desert is dry land with very little rain."),
    ("Why do birds fly?", "Birds fly by moving their wings and using air to lift their bodies."),
    ("What is a school?", "A school is a place where children and students learn."),
    ("How can I be polite?", "Say please and thank you, listen, and speak kindly."),
    ("What is a train?", "A train is a vehicle that travels on rails and carries people or goods."),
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

random.seed(51)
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

with open("chat_data_v13.txt", "w", encoding="utf-8") as file:
    for question, answer in unique_examples:
        file.write(f"User: {question}\n")
        file.write(f"Assistant: {answer}\n\n")

text = open("chat_data_v13.txt", "r", encoding="utf-8").read()
print("Stage 2 dataset v13 created: chat_data_v13.txt")
print("Target: protect Japan, Egypt, days, Canada, gravity, website and water, keep v13 fixes.")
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
print("Dataset v12 had 514 examples. Dataset v13 adds protection contrasts and broader general topics.")
print("Dataset v13 is shuffled, so training and validation both contain mixed topics.")
