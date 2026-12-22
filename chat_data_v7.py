import random

examples = []

def add(question, answer):
    examples.append((question, answer))

# Start from dataset v6: balanced, shuffled, France and Python focus.
with open("chat_data_v6.txt", "r", encoding="utf-8") as file:
    old_text = file.read()

for block in old_text.strip().split("\n\n"):
    lines = block.strip().split("\n")
    if len(lines) >= 2 and lines[0].startswith("User: ") and lines[1].startswith("Assistant: "):
        add(lines[0][6:], lines[1][11:])

# Lowercase France focus.
lowercase_france = [
    ("what is the capital of france?", "The capital of France is Paris."),
    ("what is the capital city of france?", "The capital city of France is Paris."),
    ("name the capital of france", "The capital of France is Paris."),
    ("capital of france?", "The capital of France is Paris."),
    ("which city is the capital of france?", "Paris is the capital of France."),
    ("tell me the capital of france", "The capital of France is Paris."),
]
for question, answer in lowercase_france:
    add(question, answer)

# Mercury focus.
mercury = [
    ("Which planet is closest to the Sun?", "Mercury is the closest planet to the Sun."),
    ("which planet is closest to the sun?", "Mercury is the closest planet to the Sun."),
    ("What is the nearest planet to the Sun?", "Mercury is the nearest planet to the Sun."),
    ("Name the closest planet to the Sun.", "Mercury is the closest planet to the Sun."),
    ("Is Mercury close to the Sun?", "Yes. Mercury is the closest planet to the Sun."),
    ("Tell me about Mercury.", "Mercury is the smallest planet and the closest planet to the Sun."),
]
for question, answer in mercury:
    add(question, answer)

# Broader general topics so the dataset stays general.
general = [
    ("What is the capital of Mexico?", "The capital of Mexico is Mexico City."),
    ("What is the capital of Turkey?", "The capital of Turkey is Ankara."),
    ("What is the capital of South Korea?", "The capital of South Korea is Seoul."),
    ("Why do we sleep?", "We sleep so the body and brain can rest and recover."),
    ("What is a volcano?", "A volcano is an opening in the Earth where lava can come out."),
    ("How do plants grow?", "Plants grow with sunlight, water, air and nutrients from the soil."),
    ("What does brave mean?", "Brave means doing something even when it is hard or scary."),
    ("What does patient mean?", "Patient means waiting calmly without getting angry."),
    ("How can I make a budget?", "Write your income, write your spending, and plan saving first."),
    ("What is a password?", "A password is a secret word or code used to protect an account."),
    ("What is a computer?", "A computer is a machine that stores and processes information."),
    ("Can you help me plan?", "Yes. Tell me your goal and we can make small steps."),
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

random.seed(45)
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

with open("chat_data_v7.txt", "w", encoding="utf-8") as file:
    for question, answer in unique_examples:
        file.write(f"User: {question}\n")
        file.write(f"Assistant: {answer}\n\n")

text = open("chat_data_v7.txt", "r", encoding="utf-8").read()
print("Stage 2 dataset v7 created: chat_data_v7.txt")
print("Target: fix lowercase France and Mercury, with broader general topics.")
print("Examples:", len(unique_examples))
print("Characters:", len(text))
print("Vocabulary size:", len(set(text)))
print("Maths examples:", maths_count)
print(f"Maths percentage: {maths_count / len(unique_examples) * 100:.1f}%")
print("France/Paris examples:", france_count)
print("Lowercase France examples:", lowercase_france_count)
print("Mercury examples:", mercury_count)
print("Python examples:", python_count)
print("Dataset v6 had 417 examples. Dataset v7 adds lowercase France, Mercury and more general topics.")
print("Dataset v7 is shuffled, so training and validation both contain mixed topics.")
