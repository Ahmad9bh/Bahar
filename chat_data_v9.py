import random

examples = []

def add(question, answer):
    examples.append((question, answer))

# Start from dataset v8: balanced, shuffled, maker/days/maths protection.
with open("chat_data_v8.txt", "r", encoding="utf-8") as file:
    old_text = file.read()

for block in old_text.strip().split("\n\n"):
    lines = block.strip().split("\n")
    if len(lines) >= 2 and lines[0].startswith("User: ") and lines[1].startswith("Assistant: "):
        add(lines[0][6:], lines[1][11:])

# Maker focus.
maker = [
    ("Who made you?", "Ahmad built and trained me from scratch."),
    ("who made you?", "Ahmad built and trained me from scratch."),
    ("Who built Bahar?", "Ahmad built Bahar and trained it from scratch."),
    ("Who created you?", "Ahmad created me and trained me from scratch."),
    ("Who is your creator?", "My creator is Ahmad. He built and trained me from scratch."),
    ("Did Ahmad build you?", "Yes. Ahmad built and trained me from scratch."),
    ("Tell me who made Bahar.", "Ahmad made Bahar and trained it from scratch."),
    ("Who trained you?", "Ahmad trained me from scratch."),
]
for question, answer in maker:
    add(question, answer)

# Mercury focus.
mercury = [
    ("Which planet is closest to the Sun?", "Mercury is the closest planet to the Sun."),
    ("which planet is closest to the sun?", "Mercury is the closest planet to the Sun."),
    ("What planet is nearest the Sun?", "Mercury is the nearest planet to the Sun."),
    ("Name the planet closest to the Sun.", "Mercury is the closest planet to the Sun."),
    ("Is Mercury the closest planet?", "Yes. Mercury is the closest planet to the Sun."),
    ("Tell me about the planet Mercury.", "Mercury is the smallest planet and the closest planet to the Sun."),
    ("Which planet is first from the Sun?", "Mercury is the first planet from the Sun."),
    ("What is Mercury?", "Mercury is a planet. It is the closest planet to the Sun."),
]
for question, answer in mercury:
    add(question, answer)

# Broader general topics so the dataset stays general.
general = [
    ("What is the capital of Denmark?", "The capital of Denmark is Copenhagen."),
    ("What is the capital of Ireland?", "The capital of Ireland is Dublin."),
    ("What is the capital of Portugal?", "The capital of Portugal is Lisbon."),
    ("Why do we drink water?", "We drink water because the body needs it to live."),
    ("What is a mountain?", "A mountain is a very high area of land."),
    ("How does a bicycle move?", "A bicycle moves when the rider pushes the pedals and turns the wheels."),
    ("What does simple mean?", "Simple means easy to understand or not complicated."),
    ("What does strong mean?", "Strong means having power or not easily broken."),
    ("How can I focus?", "Remove distractions, choose one task, and work for a short time."),
    ("What is a keyboard?", "A keyboard is used to type letters and numbers into a computer."),
    ("What is a screen?", "A screen shows pictures and words from a computer or phone."),
    ("Can you help me remember?", "Yes. We can make a short list and repeat it together."),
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

random.seed(47)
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

with open("chat_data_v9.txt", "w", encoding="utf-8") as file:
    for question, answer in unique_examples:
        file.write(f"User: {question}\n")
        file.write(f"Assistant: {answer}\n\n")

text = open("chat_data_v9.txt", "r", encoding="utf-8").read()
print("Stage 2 dataset v9 created: chat_data_v9.txt")
print("Target: fix maker and Mercury, keep lowercase, days and maths.")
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
print("Dataset v8 had 452 examples. Dataset v9 adds maker and Mercury focus and more general topics.")
print("Dataset v9 is shuffled, so training and validation both contain mixed topics.")
