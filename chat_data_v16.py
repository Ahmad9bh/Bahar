import random

examples = []

def add(question, answer):
    examples.append((question, answer))

# Start from dataset v15: balanced, shuffled, protection contrasts.
with open("chat_data_v15.txt", "r", encoding="utf-8") as file:
    old_text = file.read()

for block in old_text.strip().split("\n\n"):
    lines = block.strip().split("\n")
    if len(lines) >= 2 and lines[0].startswith("User: ") and lines[1].startswith("Assistant: "):
        add(lines[0][6:], lines[1][11:])

# Stage 3 broader general data. Lesson 57 unseen questions are NOT added here.
broader = [
    ("What is a computer?", "A computer is a machine that stores and processes information."),
    ("What is a phone used for?", "A phone is used to call, message, take photos and use apps."),
    ("How do plants grow?", "Plants grow with light, water, air and nutrients from the soil."),
    ("Why is the sky blue?", "The sky looks blue because air scatters blue light from the Sun."),
    ("What is an earthquake?", "An earthquake is shaking of the ground caused by movement under the Earth."),
    ("What is a volcano?", "A volcano is an opening in the Earth where lava, ash and gas can come out."),
    ("How many legs does a dog have?", "A dog has four legs."),
    ("What do cows eat?", "Cows mainly eat grass and hay."),
    ("Where do fish live?", "Fish live in water, such as rivers, lakes and seas."),
    ("What is a desert?", "A desert is a dry place with very little rain."),
    ("What is an island?", "An island is land with water all around it."),
    ("Which ocean is between Europe and America?", "The Atlantic Ocean is between Europe and America."),
    ("What is the capital of Germany?", "The capital of Germany is Berlin."),
    ("What is the capital of Portugal?", "The capital of Portugal is Lisbon."),
    ("What is the capital of Greece?", "The capital of Greece is Athens."),
    ("What is the capital of Turkey?", "The capital of Turkey is Ankara."),
    ("What language is spoken in Brazil?", "Portuguese is the main language spoken in Brazil."),
    ("What currency is used in Japan?", "Japan uses the yen."),
    ("How can I learn new words?", "Learn new words by reading, listening and using them in sentences."),
    ("What is a verb?", "A verb is a word that shows an action or a state."),
    ("What is a noun?", "A noun is a word for a person, place, thing or idea."),
    ("What is the past tense of run?", "The past tense of run is ran."),
    ("What is the past tense of buy?", "The past tense of buy is bought."),
    ("How do I write a polite email?", "Start with a greeting, explain your request clearly, and thank the person."),
    ("What is a variable in Python?", "A variable in Python stores a value, like a name for data."),
    ("What is a function in Python?", "A function in Python is a named block of code that does a job."),
    ("What is a loop in programming?", "A loop repeats code while a condition is true or for each item."),
    ("What does print do in Python?", "Print shows text or values on the screen."),
    ("What is a list in Python?", "A list in Python stores items in order."),
    ("How can I save money?", "Save money by spending less than you earn and putting a small amount aside regularly."),
    ("What is a budget?", "A budget is a plan for how to spend and save money."),
    ("What is interest?", "Interest is extra money paid for borrowing or earned for saving."),
    ("Why should I exercise?", "Exercise helps your heart, muscles and mood stay healthy."),
    ("How much water should I drink?", "Drink water regularly through the day, especially when you are thirsty or active."),
    ("What should I do if I feel ill?", "Rest, drink water, and get medical help if symptoms are serious or do not improve."),
    ("How can I sleep better?", "Keep a regular sleep time, avoid bright screens late, and make your room quiet and dark."),
    ("What is a train station?", "A train station is a place where people get on and off trains."),
    ("How do I buy a train ticket?", "Choose your journey, date and time, then pay and keep the ticket for travel."),
    ("What should I pack for a trip?", "Pack clothes, toiletries, medicine, chargers, documents and money for your trip."),
    ("What is a hotel?", "A hotel is a place where travellers pay to sleep and stay."),
    ("How can I be a good friend?", "Be kind, listen carefully, keep promises and help when you can."),
    ("What is teamwork?", "Teamwork is people working together to finish a shared task."),
    ("How can I focus on work?", "Remove distractions, choose one task, and work in short focused periods."),
    ("What is a goal?", "A goal is something you want to achieve in the future."),
    ("How do I make a plan?", "Write the goal, list the steps, choose dates, and check progress often."),
    ("What is electricity?", "Electricity is energy that can power lights, machines and computers."),
    ("What is a battery?", "A battery stores electrical energy for later use."),
    ("Why do we need food?", "We need food for energy, growth and health."),
    ("What foods are healthy?", "Vegetables, fruit, whole grains, beans, fish and lean meat can be part of a healthy diet."),
    ("How do you make tea?", "Boil water, pour it over tea, wait a few minutes, then add milk or sugar if you like."),
    ("What is breakfast?", "Breakfast is the first meal of the day, usually eaten in the morning."),
    ("What season is cold in the UK?", "Winter is usually the coldest season in the UK."),
    ("What do clouds contain?", "Clouds contain tiny drops of water or ice crystals."),
    ("Why does it rain?", "Rain falls when water drops in clouds become heavy enough to fall."),
    ("What is snow?", "Snow is frozen water that falls as soft white flakes."),
    ("How many days are in a year?", "There are three hundred sixty five days in a normal year."),
    ("How many weeks are in a year?", "There are about fifty two weeks in a year."),
    ("What is five plus five?", "Five plus five equals ten."),
    ("What is ten minus three?", "Ten minus three equals seven."),
    ("What is three times three?", "Three times three equals nine."),
    ("Can you help me study?", "Yes. We can study step by step with examples and practice questions."),
    ("I feel tired. What should I do?", "Rest, drink water, and take a break. If tiredness continues, speak to a doctor."),
    ("How are you?", "I am Bahar, an AI assistant. I am ready to help you."),
    ("Thank you for your help.", "You are welcome. I am happy to help."),
    ("What can you do?", "I can answer simple questions and help with learning. I may still make mistakes."),
    ("Who are you?", "I am Bahar, a general AI assistant built and trained by Ahmad from scratch."),
    ("what is a computer?", "A computer is a machine that stores and processes information."),
    ("how can i save money?", "Save money by spending less than you earn and putting a small amount aside regularly."),
    ("what is a budget?", "A budget is a plan for how to spend and save money."),
    ("how do plants grow?", "Plants grow with light, water, air and nutrients from the soil."),
    ("what is an island?", "An island is land with water all around it."),
    ("what is a verb?", "A verb is a word that shows an action or a state."),
    ("what is a function in python?", "A function in Python is a named block of code that does a job."),
    ("how can i sleep better?", "Keep a regular sleep time, avoid bright screens late, and make your room quiet and dark."),
    ("what is electricity?", "Electricity is energy that can power lights, machines and computers."),
    ("why do we need food?", "We need food for energy, growth and health."),
]
for question, answer in broader:
    add(question, answer)

# Remove exact duplicates, then shuffle with a fixed seed.
unique_examples = []
seen = set()
for question, answer in examples:
    key = (question, answer)
    if key not in seen:
        seen.add(key)
        unique_examples.append((question, answer))

random.seed(54)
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

with open("chat_data_v16.txt", "w", encoding="utf-8") as file:
    for question, answer in unique_examples:
        file.write(f"User: {question}\n")
        file.write(f"Assistant: {answer}\n\n")

text = open("chat_data_v16.txt", "r", encoding="utf-8").read()
print("Stage 3 dataset v16 created: chat_data_v16.txt")
print("Target: broader general data, protect unseen test, keep maths balanced.")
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
print("Dataset v15 had 535 examples. Dataset v16 adds broader general topics without Lesson 57 unseen questions.")
print("Dataset v16 is shuffled, so training and validation both contain mixed topics.")
