import random

examples = []

def add(question, answer):
    examples.append((question, answer))

# Start from dataset v10: balanced, shuffled, Python and identity focus.
with open("chat_data_v10.txt", "r", encoding="utf-8") as file:
    old_text = file.read()

for block in old_text.strip().split("\n\n"):
    lines = block.strip().split("\n")
    if len(lines) >= 2 and lines[0].startswith("User: ") and lines[1].startswith("Assistant: "):
        add(lines[0][6:], lines[1][11:])

# Broader capitals with contrasts.
capitals = [
    ("What is the capital of Spain?", "The capital of Spain is Madrid."),
    ("what is the capital of spain?", "The capital of Spain is Madrid."),
    ("Is Paris the capital of Spain?", "No. Paris is the capital of France. Madrid is the capital of Spain."),
    ("What is the capital of France?", "The capital of France is Paris."),
    ("What is the capital of Italy?", "The capital of Italy is Rome."),
    ("What is the capital of Canada?", "The capital of Canada is Ottawa."),
    ("What is the capital of Australia?", "The capital of Australia is Canberra."),
    ("What is the capital of Brazil?", "The capital of Brazil is Brasilia."),
]
for question, answer in capitals:
    add(question, answer)

# Word meanings.
meanings = [
    ("What does honest mean?", "Honest means telling the truth and not cheating."),
    ("what does honest mean?", "Honest means telling the truth and not cheating."),
    ("What does careful mean?", "Careful means doing something with attention to avoid mistakes."),
    ("What does brave mean?", "Brave means doing something even when it is hard or scary."),
    ("What does patient mean?", "Patient means waiting calmly without getting angry."),
    ("What does simple mean?", "Simple means easy to understand or not complicated."),
    ("What does strong mean?", "Strong means having power or not easily broken."),
    ("What does kind mean?", "Kind means friendly and helpful to other people."),
]
for question, answer in meanings:
    add(question, answer)

# Health, water, time and oceans.
general_facts = [
    ("Why is water important?", "Water is important because your body needs it to live and stay healthy."),
    ("why is water important?", "Water is important because your body needs it to live and stay healthy."),
    ("Why do we drink water?", "We drink water because the body needs it to live."),
    ("How many hours are in a day?", "There are twenty four hours in a day."),
    ("how many hours are in a day?", "There are twenty four hours in a day."),
    ("How many minutes are in an hour?", "There are sixty minutes in an hour."),
    ("What is the largest ocean?", "The Pacific Ocean is the largest ocean on Earth."),
    ("what is the largest ocean?", "The Pacific Ocean is the largest ocean on Earth."),
]
for question, answer in general_facts:
    add(question, answer)

# Maths varied, small.
maths = [
    ("What is two plus three?", "Two plus three equals five."),
    ("what is two plus three?", "Two plus three equals five."),
    ("What is three plus two?", "Three plus two equals five."),
    ("What is two plus two?", "Two plus two equals four."),
    ("What is four plus one?", "Four plus one equals five."),
    ("What is five minus one?", "Five minus one equals four."),
    ("What is three plus three?", "Three plus three equals six."),
    ("What is two times two?", "Two times two equals four."),
]
for question, answer in maths:
    add(question, answer)

# Broader general topics.
general = [
    ("What is gravity?", "Gravity is a force that pulls objects toward each other."),
    ("What is the internet?", "The internet is a network that connects computers around the world."),
    ("How can I improve my English?", "Practise a little every day: listen, speak, read and write simple sentences."),
    ("What is a website?", "A website is a set of pages on the internet that people open in a browser."),
    ("Why does the Moon shine?", "The Moon shines because it reflects light from the Sun."),
    ("What is a volcano?", "A volcano is an opening in the Earth where lava can come out."),
    ("How do plants grow?", "Plants grow with sunlight, water, air and nutrients from the soil."),
    ("How can I save money?", "Spend less than you earn, avoid debt, and save a small amount regularly."),
    ("What is a computer?", "A computer is a machine that stores and processes information."),
    ("Can you help me learn?", "Yes. We can learn step by step with small examples."),
    ("What can Bahar do?", "Bahar can answer simple questions and help with learning. It may still make mistakes."),
    ("Is Bahar like ChatGPT?", "Bahar has the same goal, a general AI assistant, but it is much smaller and still learning."),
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

random.seed(49)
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

with open("chat_data_v11.txt", "w", encoding="utf-8") as file:
    for question, answer in unique_examples:
        file.write(f"User: {question}\n")
        file.write(f"Assistant: {answer}\n\n")

text = open("chat_data_v11.txt", "r", encoding="utf-8").read()
print("Stage 2 dataset v11 created: chat_data_v11.txt")
print("Target: broader general topics from new-question weaknesses.")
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
print("Dataset v10 had 491 examples. Dataset v11 adds broader capitals, meanings, facts, maths and general topics.")
print("Dataset v11 is shuffled, so training and validation both contain mixed topics.")
