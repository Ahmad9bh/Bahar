import random

examples = []

def add(question, answer):
    examples.append((question, answer))

# Start from dataset v7: balanced, shuffled, lowercase France and Mercury focus.
with open("chat_data_v7.txt", "r", encoding="utf-8") as file:
    old_text = file.read()

for block in old_text.strip().split("\n\n"):
    lines = block.strip().split("\n")
    if len(lines) >= 2 and lines[0].startswith("User: ") and lines[1].startswith("Assistant: "):
        add(lines[0][6:], lines[1][11:])

# Maker protection.
maker = [
    ("Who made you?", "Ahmad built and trained me from scratch."),
    ("who made you?", "Ahmad built and trained me from scratch."),
    ("Who built you?", "Ahmad built and trained me from scratch."),
    ("Who created Bahar?", "Ahmad created Bahar and trained it from scratch."),
    ("Who is your maker?", "My maker is Ahmad. He built and trained me from scratch."),
    ("Did Ahmad make you?", "Yes. Ahmad built and trained me from scratch."),
]
for question, answer in maker:
    add(question, answer)

# Days protection.
days = [
    ("How many days are in a week?", "There are seven days in a week."),
    ("how many days are in a week?", "There are seven days in a week."),
    ("How many days in a week?", "There are seven days in a week."),
    ("Name the days of the week.", "Monday, Tuesday, Wednesday, Thursday, Friday, Saturday and Sunday."),
    ("How many hours are in a day?", "There are twenty four hours in a day."),
    ("How many minutes are in an hour?", "There are sixty minutes in an hour."),
]
for question, answer in days:
    add(question, answer)

# Maths protection, small and varied.
maths = [
    ("What is two plus two?", "Two plus two equals four."),
    ("what is two plus two?", "Two plus two equals four."),
    ("What is two plus three?", "Two plus three equals five."),
    ("What is three plus three?", "Three plus three equals six."),
    ("What is five minus two?", "Five minus two equals three."),
    ("What is two times three?", "Two times three equals six."),
]
for question, answer in maths:
    add(question, answer)

# Broader general topics so the dataset stays general.
general = [
    ("What is the capital of Norway?", "The capital of Norway is Oslo."),
    ("What is the capital of Sweden?", "The capital of Sweden is Stockholm."),
    ("What is the capital of Finland?", "The capital of Finland is Helsinki."),
    ("Why is exercise good?", "Exercise is good because it helps the body and mind stay healthy."),
    ("What is a river?", "A river is water that flows across land to a lake or sea."),
    ("How do birds fly?", "Birds fly by moving their wings to push air down."),
    ("What does kind mean?", "Kind means friendly and helpful to other people."),
    ("What does quick mean?", "Quick means fast or done in a short time."),
    ("How can I learn coding?", "Start small, write code every day, and fix one error at a time."),
    ("What is a file?", "A file is stored information on a computer, like text or a picture."),
    ("What is a folder?", "A folder is a place on a computer where files are kept together."),
    ("Can you help me study?", "Yes. Tell me the topic and we can study step by step."),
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

random.seed(46)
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

with open("chat_data_v8.txt", "w", encoding="utf-8") as file:
    for question, answer in unique_examples:
        file.write(f"User: {question}\n")
        file.write(f"Assistant: {answer}\n\n")

text = open("chat_data_v8.txt", "r", encoding="utf-8").read()
print("Stage 2 dataset v8 created: chat_data_v8.txt")
print("Target: protect maker, days and maths, keep lowercase France and Mercury.")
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
print("Dataset v7 had 436 examples. Dataset v8 adds maker, days, maths protection and more general topics.")
print("Dataset v8 is shuffled, so training and validation both contain mixed topics.")
