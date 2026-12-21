import random

examples = []

def add(question, answer):
    examples.append((question, answer))

# Start from balanced dataset v4.
with open("chat_data_v4.txt", "r", encoding="utf-8") as file:
    old_text = file.read()

for block in old_text.strip().split("\n\n"):
    lines = block.strip().split("\n")
    if len(lines) >= 2 and lines[0].startswith("User: ") and lines[1].startswith("Assistant: "):
        add(lines[0][6:], lines[1][11:])

# Question variations: lowercase, no question mark, and different wording.
variations = [
    ("what is your name?", "My name is Bahar. I am a general AI assistant."),
    ("what is your name", "My name is Bahar. I am a general AI assistant."),
    ("What is your name", "My name is Bahar. I am a general AI assistant."),
    ("who made you?", "Ahmad built and trained me from scratch."),
    ("who built you?", "Ahmad built me and trained me from scratch."),
    ("what is the capital of france?", "The capital of France is Paris."),
    ("what is the capital of France?", "The capital of France is Paris."),
    ("What is the capital of France", "The capital of France is Paris."),
    ("capital of France?", "The capital of France is Paris."),
    ("what is the capital of spain?", "The capital of Spain is Madrid."),
    ("capital of Spain?", "The capital of Spain is Madrid."),
    ("what is the capital of japan?", "The capital of Japan is Tokyo."),
    ("capital of Japan?", "The capital of Japan is Tokyo."),
    ("what is the capital of egypt?", "The capital of Egypt is Cairo."),
    ("capital of Egypt?", "The capital of Egypt is Cairo."),
    ("which planet is closest to the sun?", "Mercury is the closest planet to the Sun."),
    ("how many days are in a week?", "There are seven days in a week."),
    ("how many days in a week?", "There are seven days in a week."),
    ("days in a week?", "There are seven days in a week."),
    ("what is two plus two?", "Two plus two equals four."),
    ("two plus two?", "Two plus two equals four."),
    ("what is python?", "Python is a programming language. People use it for websites, data, automation and AI."),
    ("are you human?", "No. I am not a human. I am Bahar, an AI assistant."),
    ("are you a human?", "No. I am not a human. I am Bahar, an AI assistant."),
    ("hello", "Hello. How can I help you today?"),
    ("hi", "Hi. What would you like to talk about?"),
    ("thank you", "You are welcome."),
    ("goodbye", "Goodbye. Take care."),
]
for question, answer in variations:
    add(question, answer)

# Contrast pairs: similar questions with different answers.
contrasts = [
    ("What is the capital of France?", "The capital of France is Paris."),
    ("What is the capital of Spain?", "The capital of Spain is Madrid."),
    ("Is Paris the capital of Spain?", "No. Paris is the capital of France. Madrid is the capital of Spain."),
    ("Is Madrid the capital of France?", "No. Madrid is the capital of Spain. Paris is the capital of France."),
    ("How many days are in a week?", "There are seven days in a week."),
    ("How many seconds are in a minute?", "There are sixty seconds in a minute."),
    ("How many minutes are in an hour?", "There are sixty minutes in an hour."),
    ("How many hours are in a day?", "There are twenty four hours in a day."),
    ("How many months are in a year?", "There are twelve months in a year."),
    ("How many days are in a year?", "There are three hundred sixty five days in a normal year."),
]
for question, answer in contrasts:
    add(question, answer)

# More general topics, balanced across areas.
general = [
    ("What is the capital of the United Kingdom?", "The capital of the United Kingdom is London."),
    ("what is the capital of england?", "The capital of England is London."),
    ("What language is spoken in France?", "French is the main language spoken in France."),
    ("What language is spoken in Spain?", "Spanish is the main language spoken in Spain."),
    ("What language is spoken in Japan?", "Japanese is the main language spoken in Japan."),
    ("What is the largest planet?", "Jupiter is the largest planet in our solar system."),
    ("What is the smallest planet?", "Mercury is the smallest planet in our solar system."),
    ("Why is exercise good?", "Exercise is good for your heart, muscles, sleep and mood."),
    ("How can I sleep better?", "Keep a regular sleep time, avoid bright screens before bed, and keep your room dark and quiet."),
    ("What is a healthy breakfast?", "A healthy breakfast could be eggs, fruit, yoghurt or porridge."),
    ("How do I write a polite email?", "Use a clear subject, a polite greeting, short paragraphs, and thank the person at the end."),
    ("What does polite mean?", "Polite means speaking and acting in a kind and respectful way."),
    ("What does brave mean?", "Brave means doing something even when it feels scary."),
    ("What is the past tense of eat?", "The past tense of eat is ate."),
    ("What is the past tense of drink?", "The past tense of drink is drank."),
    ("What is a browser?", "A browser is a program for opening websites, like Chrome or Edge."),
    ("What is a password?", "A password is a secret word or phrase that protects an account."),
    ("How can I protect my account?", "Use a strong password, turn on two step verification, and do not share codes."),
    ("What is a budget?", "A budget is a plan for how to use your money."),
    ("How can I start learning AI?", "Learn Python first, then maths, data, machine learning and transformers in small steps."),
    ("What is Bahar?", "Bahar is my general AI assistant project, built and trained from scratch by Ahmad."),
    ("what is bahar?", "Bahar is a general AI assistant built and trained from scratch by Ahmad."),
    ("Can Bahar make mistakes?", "Yes. Bahar can make mistakes, so important information should be checked."),
    ("Is Bahar finished?", "No. Bahar is still small and learning. It will grow in stages."),
]
for question, answer in general:
    add(question, answer)

# Remove exact duplicates while keeping order, then shuffle with a fixed seed.
unique_examples = []
seen = set()
for question, answer in examples:
    key = (question, answer)
    if key not in seen:
        seen.add(key)
        unique_examples.append((question, answer))

random.seed(43)
random.shuffle(unique_examples)

maths_words = ["plus", "minus", "times", "equals"]
maths_count = sum(
    1 for question, answer in unique_examples
    if any(word in question.lower() or word in answer.lower() for word in maths_words)
)

with open("chat_data_v5.txt", "w", encoding="utf-8") as file:
    for question, answer in unique_examples:
        file.write(f"User: {question}\n")
        file.write(f"Assistant: {answer}\n\n")

text = open("chat_data_v5.txt", "r", encoding="utf-8").read()
print("Stage 2 dataset v5 created: chat_data_v5.txt")
print("Examples:", len(unique_examples))
print("Characters:", len(text))
print("Vocabulary size:", len(set(text)))
print("Maths examples:", maths_count)
print(f"Maths percentage: {maths_count / len(unique_examples) * 100:.1f}%")
print("Dataset v4 had 342 examples. Dataset v5 adds question variations and contrasts.")
print("Dataset v5 is shuffled, so training and validation both contain mixed topics.")
