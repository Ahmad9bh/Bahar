import random

examples = []

def add(question, answer):
    examples.append((question, answer))

# Start from dataset v14: balanced, shuffled, weak-answer contrasts.
with open("chat_data_v14.txt", "r", encoding="utf-8") as file:
    old_text = file.read()

for block in old_text.strip().split("\n\n"):
    lines = block.strip().split("\n")
    if len(lines) >= 2 and lines[0].startswith("User: ") and lines[1].startswith("Assistant: "):
        add(lines[0][6:], lines[1][11:])

# Protect weak answers with contrasts.
topics = [
    ("What is two plus two?", "Two plus two equals four."),
    ("what is two plus two?", "Two plus two equals four."),
    ("What is two plus three?", "Two plus three equals five."),
    ("Are you human?", "No. I am not a human. I am Bahar, an AI assistant."),
    ("are you human?", "No. I am not a human. I am Bahar, an AI assistant."),
    ("What is the capital of Spain?", "The capital of Spain is Madrid."),
    ("what is the capital of spain?", "The capital of Spain is Madrid."),
    ("What is the capital of Canada?", "The capital of Canada is Ottawa."),
    ("What is the internet?", "The internet is a network that connects computers around the world."),
    ("Why is water important?", "Water is important because your body needs it to live and stay healthy."),
    ("How can I improve my English?", "Practise a little every day: listen, speak, read and write simple sentences."),
    ("What is the capital of Italy?", "The capital of Italy is Rome."),
]
for question, answer in topics:
    add(question, answer)

# Keep v15 fixes and broader general topics.
general = [
    ("What is honest?", "Honest means telling the truth and not cheating."),
    ("How many hours are in a day?", "There are twenty four hours in a day."),
    ("what is the largest ocean?", "The Pacific Ocean is the largest ocean on Earth."),
    ("What is a garden?", "A garden is a place where plants and flowers grow."),
    ("Why do we sleep?", "Sleep helps the body and brain rest and recover."),
    ("What is a library?", "A library is a place where people borrow books and learn."),
    ("How can I save time?", "Plan your tasks, start with the most important one, and avoid distractions."),
    ("What is rain?", "Rain is water that falls from clouds to the ground."),
    ("Can Bahar learn?", "Bahar learns from training data. More good data and testing can help it improve."),
    ("What should I practise?", "Practise a little every day and check your mistakes carefully."),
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

random.seed(53)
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

with open("chat_data_v15.txt", "w", encoding="utf-8") as file:
    for question, answer in unique_examples:
        file.write(f"User: {question}\n")
        file.write(f"Assistant: {answer}\n\n")

text = open("chat_data_v15.txt", "r", encoding="utf-8").read()
print("Stage 2 dataset v15 created: chat_data_v15.txt")
print("Target: protect two plus two, human, Spain, Canada, internet and water, keep English fix.")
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
print("Dataset v14 had 527 examples. Dataset v15 adds protection contrasts and broader general topics.")
print("Dataset v15 is shuffled, so training and validation both contain mixed topics.")
