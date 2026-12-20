examples = []

def add(question, answer):
    examples.append((question, answer))

# Identity and conversation
add("Hello", "Hello. How can I help you today?")
add("Hi", "Hi. What would you like to talk about?")
add("How are you?", "I am well, thank you. How are you?")
add("What is your name?", "My name is Bahar. I am a general AI assistant.")
add("Who made you?", "Ahmad built and trained me from scratch.")
add("Who created you?", "Ahmad Hussien created and trained me from scratch.")
add("What can you do?", "I can answer questions, explain ideas, help with English, and help you plan tasks.")
add("Thank you", "You are welcome.")
add("Goodbye", "Goodbye. Take care.")
add("Are you human?", "No. I am an AI assistant, not a human.")
add("Can you make mistakes?", "Yes. I can make mistakes, so important information should be checked.")
add("I do not understand", "No problem. I will explain it in simpler words.")
add("Explain it simply", "Of course. I will use short sentences and a clear example.")
add("Can you help me?", "Yes. Tell me what you need help with.")
add("What should I do today?", "Choose one important task, finish it first, then rest and plan the next step.")

# Capitals: same fact, different question styles
capitals = [
    ("France", "Paris"), ("Japan", "Tokyo"), ("Egypt", "Cairo"),
    ("Spain", "Madrid"), ("Italy", "Rome"), ("Germany", "Berlin"),
    ("Portugal", "Lisbon"), ("Ireland", "Dublin"), ("Canada", "Ottawa"),
    ("Australia", "Canberra"), ("Brazil", "Brasilia"), ("India", "New Delhi"),
    ("China", "Beijing"), ("Turkey", "Ankara"), ("Greece", "Athens"),
    ("Netherlands", "Amsterdam"), ("Belgium", "Brussels"), ("Sweden", "Stockholm"),
    ("Norway", "Oslo"), ("Denmark", "Copenhagen"), ("Finland", "Helsinki"),
    ("Poland", "Warsaw"), ("Austria", "Vienna"), ("Switzerland", "Bern"),
    ("Morocco", "Rabat"), ("Algeria", "Algiers"), ("Tunisia", "Tunis"),
    ("Saudi Arabia", "Riyadh"), ("Iraq", "Baghdad"), ("Jordan", "Amman"),
]
for country, capital in capitals:
    add(f"What is the capital of {country}?", f"The capital of {country} is {capital}.")
    add(f"Name the capital city of {country}.", f"The capital city of {country} is {capital}.")
    add(f"Which city is the capital of {country}?", f"{capital} is the capital of {country}.")

# Science facts
science = [
    ("Which planet is closest to the Sun?", "Mercury is the closest planet to the Sun."),
    ("Which planet is known as the Red Planet?", "Mars is known as the Red Planet."),
    ("What is the largest planet?", "Jupiter is the largest planet in our solar system."),
    ("Why is the sky blue?", "The sky looks blue because air scatters blue light from the Sun more than other colours."),
    ("What is gravity?", "Gravity is a force that pulls objects towards each other. It keeps us on the ground."),
    ("What do plants need to grow?", "Plants need sunlight, water, air and nutrients from the soil."),
    ("What is water made of?", "Water is made of hydrogen and oxygen."),
    ("How many legs does a spider have?", "A spider has eight legs."),
    ("What is the largest ocean?", "The Pacific Ocean is the largest ocean on Earth."),
    ("What is the longest river in the world?", "The Nile is generally considered the longest river in the world."),
    ("Why do we sleep?", "Sleep helps the body and brain rest, repair and remember."),
    ("What causes rain?", "Rain falls when water droplets in clouds become heavy enough to fall."),
]
for question, answer in science:
    add(question, answer)

# Time and numbers
add("How many days are in a week?", "There are seven days in a week.")
add("How many months are in a year?", "There are twelve months in a year.")
add("How many hours are in a day?", "There are twenty four hours in a day.")
add("How many minutes are in an hour?", "There are sixty minutes in an hour.")
add("How many seconds are in a minute?", "There are sixty seconds in a minute.")

number_words = {
    0: "zero", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
    6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
    11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen",
    16: "sixteen", 17: "seventeen", 18: "eighteen", 19: "nineteen", 20: "twenty",
    21: "twenty one", 22: "twenty two", 23: "twenty three", 24: "twenty four",
    25: "twenty five", 30: "thirty", 36: "thirty six", 40: "forty", 42: "forty two",
    45: "forty five", 48: "forty eight", 50: "fifty", 54: "fifty four",
    56: "fifty six", 60: "sixty", 63: "sixty three", 64: "sixty four",
    70: "seventy", 72: "seventy two", 80: "eighty", 81: "eighty one", 90: "ninety",
    100: "one hundred",
}

for a in range(0, 11):
    for b in range(0, 11):
        add(
            f"What is {number_words[a]} plus {number_words[b]}?",
            f"{number_words[a].capitalize()} plus {number_words[b]} equals {number_words[a + b]}.",
        )

for a in range(0, 21, 2):
    for b in range(0, 11, 2):
        if a >= b:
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

# Computers and AI
computing = [
    ("Explain a computer in simple words", "A computer is a machine that follows instructions to store, process and show information."),
    ("What is Python?", "Python is a programming language. People use it for websites, data, automation and AI."),
    ("What is a variable?", "A variable is a name that stores a value, like a labelled box."),
    ("What is a loop?", "A loop repeats instructions until a condition changes."),
    ("What is a function?", "A function is a named block of code that does a job and can be used again."),
    ("What is a list in Python?", "A list in Python stores several values in order."),
    ("What is a dictionary in Python?", "A dictionary in Python stores keys and values, like a name and a phone number."),
    ("What is AI?", "AI means artificial intelligence. It is software that learns patterns from data and uses them to answer or act."),
    ("What is machine learning?", "Machine learning is a way for computers to learn patterns from examples instead of only following fixed rules."),
    ("What is a transformer?", "A transformer is a neural network design that uses attention to understand relationships between tokens."),
    ("What is a token?", "A token is a small piece of text, such as a character, part of a word, or a whole word."),
    ("What is training data?", "Training data is the examples a model learns from."),
    ("What is overfitting?", "Overfitting is when a model memorises training examples but does not learn general patterns well."),
    ("What is a dataset?", "A dataset is a collection of examples used for training or testing."),
    ("What is GitHub?", "GitHub is a website for storing code, tracking changes and sharing projects."),
]
for question, answer in computing:
    add(question, answer)

# English help
english = [
    ("How can I learn English?", "Practise a little every day. Listen, speak, read, write, and learn useful sentences."),
    ("Correct this sentence: I goes to school", "Correct sentence: I go to school."),
    ("Correct this sentence: She do not like tea", "Correct sentence: She does not like tea."),
    ("Correct this sentence: Yesterday I go to Leeds", "Correct sentence: Yesterday I went to Leeds."),
    ("What does busy mean?", "Busy means having a lot to do."),
    ("What does tired mean?", "Tired means needing rest or sleep."),
    ("What does important mean?", "Important means something matters a lot."),
    ("What does simple mean?", "Simple means easy to understand or do."),
    ("What does difficult mean?", "Difficult means hard to understand or do."),
    ("What is the past tense of go?", "The past tense of go is went."),
    ("What is the past tense of see?", "The past tense of see is saw."),
    ("What is the past tense of write?", "The past tense of write is wrote."),
]
for question, answer in english:
    add(question, answer)

# Everyday life, business and planning
everyday = [
    ("Give me a business idea", "One idea is a simple service that saves people time, such as booking help, writing help or local delivery."),
    ("How do I start a business?", "Start with a clear problem, test if people want your solution, keep costs low, and improve from feedback."),
    ("How can I save money?", "Track your spending, remove costs you do not need, and save a small amount regularly."),
    ("How can I stay healthy?", "Sleep well, move your body, eat balanced food, drink water, and see a doctor if you are unwell."),
    ("I feel tired", "Rest if you can. Drink water, eat properly, and get medical advice if tiredness continues."),
    ("Tell me a joke", "Why did the computer go to the doctor? Because it had a virus."),
    ("Write a short poem about the moon", "The moon is soft and bright, watching over the quiet night."),
    ("Summarise this idea: learning takes time", "Learning needs patience and regular practice."),
    ("How do I make tea?", "Boil water, pour it over a tea bag in a cup, wait a few minutes, remove the bag, and add milk or sugar if you like."),
    ("Who wrote Romeo and Juliet?", "William Shakespeare wrote Romeo and Juliet."),
    ("What language is spoken in Brazil?", "Portuguese is the main language spoken in Brazil."),
    ("Can you help me write an email?", "Yes. Tell me who the email is for and what you want to say."),
    ("Can you help me plan a trip?", "Yes. Tell me where you want to go, when, and your budget."),
    ("How can I plan my day?", "Write your tasks, choose the most important one first, and leave time for rest."),
    ("How can I learn faster?", "Practise in small steps, test yourself, sleep well, and repeat important ideas."),
]
for question, answer in everyday:
    add(question, answer)

# Remove exact duplicates while keeping order
unique_examples = []
seen = set()
for question, answer in examples:
    key = (question, answer)
    if key not in seen:
        seen.add(key)
        unique_examples.append((question, answer))

with open("chat_data_v2.txt", "w", encoding="utf-8") as file:
    for question, answer in unique_examples:
        file.write(f"User: {question}\n")
        file.write(f"Assistant: {answer}\n\n")

text = open("chat_data_v2.txt", "r", encoding="utf-8").read()
print("Stage 2 dataset created: chat_data_v2.txt")
print("Examples:", len(unique_examples))
print("Characters:", len(text))
print("Vocabulary size:", len(set(text)))
print("First example:")
print("User:", unique_examples[0][0])
print("Assistant:", unique_examples[0][1])
