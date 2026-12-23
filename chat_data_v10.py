import random

examples = []

def add(question, answer):
    examples.append((question, answer))

# Start from dataset v9: balanced, shuffled, maker and Mercury focus.
with open("chat_data_v9.txt", "r", encoding="utf-8") as file:
    old_text = file.read()

for block in old_text.strip().split("\n\n"):
    lines = block.strip().split("\n")
    if len(lines) >= 2 and lines[0].startswith("User: ") and lines[1].startswith("Assistant: "):
        add(lines[0][6:], lines[1][11:])

# Python focus.
python_examples = [
    ("What is Python?", "Python is a programming language. People use it for websites, data, automation and AI."),
    ("what is python?", "Python is a programming language. People use it for websites, data, automation and AI."),
    ("Tell me about Python.", "Python is a programming language used for websites, data, automation and AI."),
    ("Is Python a programming language?", "Yes. Python is a programming language."),
    ("What is Python used for?", "Python is used for websites, data, automation, science and AI."),
    ("What can Python do?", "Python can build websites, tools, data programs and AI models."),
    ("What is a list in Python?", "A list in Python stores items in order, like names or numbers."),
    ("What is a function in Python?", "A function in Python is a named block of code that does a job."),
]
for question, answer in python_examples:
    add(question, answer)

# Human identity focus.
identity = [
    ("Are you human?", "No. I am not a human. I am Bahar, an AI assistant."),
    ("are you human?", "No. I am not a human. I am Bahar, an AI assistant."),
    ("Are you a person?", "No. I am not a person. I am Bahar, an AI assistant."),
    ("are you a person?", "No. I am not a person. I am Bahar, an AI assistant."),
    ("Are you alive?", "No. I am not alive. I am Bahar, an AI assistant."),
    ("Do you have a body?", "No. I do not have a body. I am Bahar, an AI assistant."),
    ("What are you?", "I am Bahar, a general AI assistant built and trained by Ahmad."),
    ("what are you?", "I am Bahar, a general AI assistant built and trained by Ahmad."),
]
for question, answer in identity:
    add(question, answer)

# Broader general topics so the dataset stays general.
general = [
    ("What is the capital of Greece?", "The capital of Greece is Athens."),
    ("What is the capital of Poland?", "The capital of Poland is Warsaw."),
    ("What is the capital of Hungary?", "The capital of Hungary is Budapest."),
    ("Why do we eat food?", "We eat food to give the body energy and nutrients."),
    ("What is a desert?", "A desert is a dry place with very little rain."),
    ("How does a train move?", "A train moves on rails using an engine or electric power."),
    ("What does empty mean?", "Empty means having nothing inside."),
    ("What does full mean?", "Full means having as much as possible inside."),
    ("How can I be organised?", "Make a list, do one task at a time, and keep things in one place."),
    ("What is a mouse?", "A computer mouse is used to move and click on a screen."),
    ("What is a printer?", "A printer puts words and pictures from a computer onto paper."),
    ("Can you help me decide?", "Yes. Tell me the choices and we can compare them."),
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

random.seed(48)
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

with open("chat_data_v10.txt", "w", encoding="utf-8") as file:
    for question, answer in unique_examples:
        file.write(f"User: {question}\n")
        file.write(f"Assistant: {answer}\n\n")

text = open("chat_data_v10.txt", "r", encoding="utf-8").read()
print("Stage 2 dataset v10 created: chat_data_v10.txt")
print("Target: fix Python and human identity, keep maker and Mercury.")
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
print("Dataset v9 had 473 examples. Dataset v10 adds Python and human identity focus and more general topics.")
print("Dataset v10 is shuffled, so training and validation both contain mixed topics.")
