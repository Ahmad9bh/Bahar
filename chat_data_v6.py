import random

examples = []

def add(question, answer):
    examples.append((question, answer))

# Start from dataset v5: balanced, shuffled, with question variations.
with open("chat_data_v5.txt", "r", encoding="utf-8") as file:
    old_text = file.read()

for block in old_text.strip().split("\n\n"):
    lines = block.strip().split("\n")
    if len(lines) >= 2 and lines[0].startswith("User: ") and lines[1].startswith("Assistant: "):
        add(lines[0][6:], lines[1][11:])

# France focus: capital-W, lowercase, and contrast with nearby capitals.
france = [
    ("What is the capital of France?", "The capital of France is Paris."),
    ("What is France's capital city?", "The capital of France is Paris."),
    ("Name the capital city of France.", "The capital of France is Paris."),
    ("Is Paris in France?", "Yes. Paris is the capital city of France."),
    ("Is Amman the capital of France?", "No. Amman is the capital of Jordan. Paris is the capital of France."),
    ("Is Madrid the capital of France?", "No. Madrid is the capital of Spain. Paris is the capital of France."),
    ("What is the capital of Jordan?", "The capital of Jordan is Amman."),
    ("What is the capital of Spain?", "The capital of Spain is Madrid."),
    ("What is the capital of Italy?", "The capital of Italy is Rome."),
    ("What is the capital of Germany?", "The capital of Germany is Berlin."),
]
for question, answer in france:
    add(question, answer)

# Python focus: programming language, not snake/verb/dictionary mixing.
python_examples = [
    ("What is Python?", "Python is a programming language. People use it for websites, data, automation and AI."),
    ("what is python?", "Python is a programming language. People use it for websites, data, automation and AI."),
    ("What is Python used for?", "Python is used for websites, data, automation, science and AI."),
    ("Is Python a programming language?", "Yes. Python is a programming language."),
    ("What can I build with Python?", "With Python you can build websites, tools, data programs and AI models."),
    ("How do I print hello in Python?", "In Python, use print with hello in quotes and brackets."),
    ("What is a variable in Python?", "A variable in Python stores a value, like a name or a number."),
    ("What is a function in Python?", "A function in Python is a named block of code that does a job."),
    ("What is a list in Python?", "A list in Python stores items in order, like names or numbers."),
    ("What is a dictionary in Python?", "A dictionary in Python stores keys and values, like a name and a phone number."),
    ("What is a verb?", "A verb is a word for an action, like run, eat or learn."),
    ("What is a snake?", "A snake is an animal with a long body and no legs."),
]
for question, answer in python_examples:
    add(question, answer)

# Broader general topics so the dataset stays general, not only France/Python.
general = [
    ("What is the capital of Canada?", "The capital of Canada is Ottawa."),
    ("What is the capital of Australia?", "The capital of Australia is Canberra."),
    ("What is the capital of Brazil?", "The capital of Brazil is Brasilia."),
    ("What is the capital of India?", "The capital of India is New Delhi."),
    ("What is the capital of China?", "The capital of China is Beijing."),
    ("What is the largest ocean?", "The Pacific Ocean is the largest ocean on Earth."),
    ("What is the longest river?", "The Nile is often called the longest river in the world."),
    ("Why does the Moon shine?", "The Moon shines because it reflects light from the Sun."),
    ("What is gravity?", "Gravity is a force that pulls objects toward each other."),
    ("How can I improve my English?", "Practise a little every day: listen, speak, read and write simple sentences."),
    ("What does careful mean?", "Careful means doing something with attention to avoid mistakes."),
    ("What does honest mean?", "Honest means telling the truth and not cheating."),
    ("How do I save money?", "Spend less than you earn, avoid debt, and save a small amount regularly."),
    ("What is interest?", "Interest is extra money paid for borrowing money, or earned for saving money."),
    ("What is a website?", "A website is a set of pages on the internet that people open in a browser."),
    ("What is the internet?", "The internet is a network that connects computers around the world."),
    ("How can I stay safe online?", "Use strong passwords, check links carefully, and never share secret codes."),
    ("What should I do if I feel ill?", "Rest, drink water, and speak to a doctor or pharmacist if you feel worse."),
    ("Why is water important?", "Water is important because your body needs it to live and stay healthy."),
    ("Can you help me write?", "Yes. Tell me what you want to write and I will help you make it clear."),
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

random.seed(44)
random.shuffle(unique_examples)

maths_words = ["plus", "minus", "times", "equals"]
maths_count = sum(
    1 for question, answer in unique_examples
    if any(word in question.lower() or word in answer.lower() for word in maths_words)
)
france_count = sum(1 for question, answer in unique_examples if "france" in question.lower() or "paris" in answer.lower())
python_count = sum(1 for question, answer in unique_examples if "python" in question.lower() or "python" in answer.lower())

with open("chat_data_v6.txt", "w", encoding="utf-8") as file:
    for question, answer in unique_examples:
        file.write(f"User: {question}\n")
        file.write(f"Assistant: {answer}\n\n")

text = open("chat_data_v6.txt", "r", encoding="utf-8").read()
print("Stage 2 dataset v6 created: chat_data_v6.txt")
print("Examples:", len(unique_examples))
print("Characters:", len(text))
print("Vocabulary size:", len(set(text)))
print("Maths examples:", maths_count)
print(f"Maths percentage: {maths_count / len(unique_examples) * 100:.1f}%")
print("France/Paris examples:", france_count)
print("Python examples:", python_count)
print("Dataset v5 had 388 examples. Dataset v6 adds France/Python contrasts and more general topics.")
print("Dataset v6 is shuffled, so training and validation both contain mixed topics.")
