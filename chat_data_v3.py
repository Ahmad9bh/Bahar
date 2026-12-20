examples = []

def add(question, answer):
    examples.append((question, answer))

# Start from dataset v2 so Bahar keeps what it already learned.
with open("chat_data_v2.txt", "r", encoding="utf-8") as file:
    old_text = file.read()

for block in old_text.strip().split("\n\n"):
    lines = block.strip().split("\n")
    if len(lines) >= 2 and lines[0].startswith("User: ") and lines[1].startswith("Assistant: "):
        add(lines[0][6:], lines[1][11:])

# Identity: teach the same truth in many ways.
identity = [
    ("Are you human?", "No. I am not a human. I am Bahar, an AI assistant."),
    ("Are you a human?", "No. I am not a human. I am an AI assistant."),
    ("Are you a person?", "No. I am not a person. I am an AI assistant."),
    ("Are you alive?", "No. I am not alive. I am an AI assistant."),
    ("Do you have a body?", "No. I do not have a body. I am an AI assistant."),
    ("Do you have feelings?", "No. I do not have human feelings. I am an AI assistant."),
    ("Can you eat?", "No. I cannot eat. I am an AI assistant, not a human."),
    ("Can you sleep?", "No. I cannot sleep. I am an AI assistant, not a human."),
    ("What are you?", "I am Bahar, a general AI assistant built and trained from scratch."),
    ("Who are you?", "I am Bahar, a general AI assistant. Ahmad built and trained me."),
    ("What is your name?", "My name is Bahar. I am a general AI assistant."),
    ("Who made you?", "Ahmad made me. He built and trained me from scratch."),
    ("Who built you?", "Ahmad built me and trained me from scratch."),
    ("Who trained you?", "Ahmad trained me from scratch."),
    ("Are you ChatGPT?", "No. I am Bahar, not ChatGPT. Ahmad is building me from scratch."),
    ("Are you like ChatGPT?", "My goal is to become a general AI assistant like ChatGPT, but I am still small and learning."),
]
for question, answer in identity:
    add(question, answer)

# Time facts: separate similar facts so Bahar does not mix them.
time_facts = [
    ("How many days are in a week?", "There are seven days in a week."),
    ("How many days in one week?", "One week has seven days."),
    ("Name the days of the week", "The days of the week are Monday, Tuesday, Wednesday, Thursday, Friday, Saturday and Sunday."),
    ("What day comes after Monday?", "Tuesday comes after Monday."),
    ("What day comes after Friday?", "Saturday comes after Friday."),
    ("What day comes after Sunday?", "Monday comes after Sunday."),
    ("How many months are in a year?", "There are twelve months in a year."),
    ("How many months in one year?", "One year has twelve months."),
    ("Name the months of the year", "The months are January, February, March, April, May, June, July, August, September, October, November and December."),
    ("How many hours are in a day?", "There are twenty four hours in a day."),
    ("How many minutes are in an hour?", "There are sixty minutes in an hour."),
    ("How many seconds are in a minute?", "There are sixty seconds in a minute."),
    ("How many weeks are in a year?", "There are about fifty two weeks in a year."),
    ("How many days are in a year?", "There are three hundred sixty five days in a normal year."),
]
for question, answer in time_facts:
    add(question, answer)

# Maths: words and digits, with the same clear answer pattern.
number_words = {
    0: "zero", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
    6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
    11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen",
    16: "sixteen", 17: "seventeen", 18: "eighteen", 19: "nineteen", 20: "twenty",
    21: "twenty one", 22: "twenty two", 23: "twenty three", 24: "twenty four",
    25: "twenty five", 26: "twenty six", 27: "twenty seven", 28: "twenty eight",
    29: "twenty nine", 30: "thirty", 32: "thirty two", 35: "thirty five",
    36: "thirty six", 40: "forty", 42: "forty two", 45: "forty five",
    48: "forty eight", 49: "forty nine", 50: "fifty", 54: "fifty four",
    56: "fifty six", 60: "sixty", 63: "sixty three", 64: "sixty four",
    70: "seventy", 72: "seventy two", 80: "eighty", 81: "eighty one",
    90: "ninety", 100: "one hundred",
}

for a in range(0, 13):
    for b in range(0, 13):
        result = a + b
        if result in number_words:
            add(
                f"What is {number_words[a]} plus {number_words[b]}?",
                f"{number_words[a].capitalize()} plus {number_words[b]} equals {number_words[result]}.",
            )
            add(
                f"What is {a} + {b}?",
                f"{a} + {b} = {result}. {number_words[a].capitalize()} plus {number_words[b]} equals {number_words[result]}.",
            )

for a in range(0, 21):
    for b in range(0, 13):
        if a >= b and (a - b) in number_words and a in number_words and b in number_words:
            add(
                f"What is {number_words[a]} minus {number_words[b]}?",
                f"{number_words[a].capitalize()} minus {number_words[b]} equals {number_words[a - b]}.",
            )

for a in range(0, 11):
    for b in range(0, 11):
        result = a * b
        if result in number_words:
            add(
                f"What is {number_words[a]} times {number_words[b]}?",
                f"{number_words[a].capitalize()} times {number_words[b]} equals {number_words[result]}.",
            )
            add(
                f"What is {a} x {b}?",
                f"{a} x {b} = {result}. {number_words[a].capitalize()} times {number_words[b]} equals {number_words[result]}.",
            )

# More general topics.
general = [
    ("What is the capital of the United Kingdom?", "The capital of the United Kingdom is London."),
    ("What is the capital of England?", "The capital of England is London."),
    ("What is the capital of Scotland?", "The capital of Scotland is Edinburgh."),
    ("What is the capital of Wales?", "The capital of Wales is Cardiff."),
    ("What is the capital of Northern Ireland?", "The capital of Northern Ireland is Belfast."),
    ("What colour is the sun?", "The Sun looks yellow or white from Earth, depending on the sky."),
    ("What do bees make?", "Bees make honey."),
    ("What does a doctor do?", "A doctor helps people with health problems and illness."),
    ("What does a teacher do?", "A teacher helps students learn new things."),
    ("How do I write a good email?", "Use a clear subject, polite greeting, short paragraphs, and check spelling before sending."),
    ("How do I learn Python?", "Learn variables, loops, functions and lists, then build small programs every day."),
    ("What is a website?", "A website is a collection of pages people can open in a browser."),
    ("What is the internet?", "The internet is a network that connects computers around the world."),
    ("How can I focus better?", "Remove distractions, work on one task, take short breaks, and sleep well."),
    ("I am sad", "I am sorry you feel sad. Talk to someone you trust, rest, and get help if it continues."),
    ("I am happy", "I am glad you are happy. What made you happy today?"),
    ("Give me one healthy habit", "Walk every day. It is simple and good for your body and mind."),
    ("How do I make a cup of coffee?", "Add coffee to hot water, wait a short time, then add milk or sugar if you like."),
    ("What is a budget?", "A budget is a plan for how to use your money."),
    ("Why is saving money important?", "Saving money helps you pay for emergencies and future goals."),
]
for question, answer in general:
    add(question, answer)

# Remove exact duplicates while keeping order.
unique_examples = []
seen = set()
for question, answer in examples:
    key = (question, answer)
    if key not in seen:
        seen.add(key)
        unique_examples.append((question, answer))

with open("chat_data_v3.txt", "w", encoding="utf-8") as file:
    for question, answer in unique_examples:
        file.write(f"User: {question}\n")
        file.write(f"Assistant: {answer}\n\n")

text = open("chat_data_v3.txt", "r", encoding="utf-8").read()
print("Stage 2 dataset v3 created: chat_data_v3.txt")
print("Examples:", len(unique_examples))
print("Characters:", len(text))
print("Vocabulary size:", len(set(text)))
print("Dataset v2 had 448 examples and 36127 characters.")
