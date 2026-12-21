import os
import random
import sys

# Stage 2, Lesson 8: balanced dataset v4
#
# Lesson from dataset v3:
# - Too much repeated maths made maths leak into other answers.
# - Examples were in blocks, so the last 10 percent used for validation
#   was mostly maths and was not a fair test of general answers.
#
# Dataset v4 fixes both problems:
# 1. Start from dataset v2, not dataset v3.
# 2. Keep only a small, spaced-out part of the old maths examples.
# 3. Add many general topics.
# 4. Shuffle all examples with a fixed seed, so training and validation
#    both contain a mix of topics.

if not os.path.exists("chat_data_v2.txt"):
    print("I cannot find chat_data_v2.txt.")
    print("Run chat_data_v2.py first, in this same folder, then run this program again.")
    sys.exit()

examples = []


def add(question, answer, category):
    examples.append((question, answer, category))


# Read dataset v2.
with open("chat_data_v2.txt", "r", encoding="utf-8") as file:
    old_text = file.read()

old_examples = []
for block in old_text.strip().split("\n\n"):
    lines = block.strip().split("\n")
    if len(lines) >= 2 and lines[0].startswith("User: ") and lines[1].startswith("Assistant: "):
        old_examples.append((lines[0][6:], lines[1][11:]))


def is_maths(question):
    question = question.lower()
    return " plus " in question or " minus " in question or " times " in question


old_maths = [(q, a) for q, a in old_examples if is_maths(q)]
old_general = [(q, a) for q, a in old_examples if not is_maths(q)]

# Keep every sixth old maths example. This keeps maths practice,
# but stops maths from taking over the dataset.
kept_maths = old_maths[::6]

for question, answer in old_general:
    add(question, answer, "general from v2")

for question, answer in kept_maths:
    add(question, answer, "maths")

# A few important maths facts in clear words.
targeted_maths = [
    ("What is two plus two?", "Two plus two equals four."),
    ("What is two plus three?", "Two plus three equals five."),
    ("What is three plus three?", "Three plus three equals six."),
    ("What is five plus five?", "Five plus five equals ten."),
    ("What is ten minus three?", "Ten minus three equals seven."),
    ("What is three times three?", "Three times three equals nine."),
]
for question, answer in targeted_maths:
    add(question, answer, "maths")

# Identity: the same truth, said in different ways.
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
    ("Are you ChatGPT?", "No. I am Bahar, not ChatGPT. Ahmad is building me from scratch."),
    ("Are you like ChatGPT?", "My goal is to become a general AI assistant like ChatGPT, but I am still small and learning."),
]
for question, answer in identity:
    add(question, answer, "identity")

# Time facts.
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
    add(question, answer, "time")

# Geography beyond capital cities.
geography = [
    ("What is the capital of the United Kingdom?", "The capital of the United Kingdom is London."),
    ("What is the capital of England?", "The capital of England is London."),
    ("What is the capital of Scotland?", "The capital of Scotland is Edinburgh."),
    ("What is the capital of Wales?", "The capital of Wales is Cardiff."),
    ("What is the capital of Northern Ireland?", "The capital of Northern Ireland is Belfast."),
    ("Which is the largest continent?", "Asia is the largest continent."),
    ("Which is the smallest continent?", "Australia is the smallest continent."),
    ("What is the longest river in Africa?", "The Nile is the longest river in Africa."),
    ("What is the largest desert in the world?", "The Sahara is the largest hot desert in the world."),
    ("Which ocean is between Europe and America?", "The Atlantic Ocean is between Europe and America."),
    ("In which country is the city of Paris?", "Paris is in France."),
    ("In which country is the city of Tokyo?", "Tokyo is in Japan."),
    ("In which country is the city of Cairo?", "Cairo is in Egypt."),
    ("What language is spoken in France?", "French is the main language spoken in France."),
    ("What language is spoken in Spain?", "Spanish is the main language spoken in Spain."),
    ("What language is spoken in Japan?", "Japanese is the main language spoken in Japan."),
    ("What language is spoken in Egypt?", "Arabic is the main language spoken in Egypt."),
    ("What is a map?", "A map is a drawing that shows places and how to travel between them."),
    ("What is an island?", "An island is land with water all around it."),
    ("What is a mountain?", "A mountain is very high land that rises above the land around it."),
]
for question, answer in geography:
    add(question, answer, "geography")

# Science and nature.
science = [
    ("What do bees make?", "Bees make honey."),
    ("What do cows drink?", "Cows drink water."),
    ("How many legs does a dog have?", "A dog has four legs."),
    ("How many legs does a bird have?", "A bird has two legs."),
    ("What does a caterpillar become?", "A caterpillar becomes a butterfly or a moth."),
    ("Why is the Moon bright at night?", "The Moon shines because it reflects light from the Sun."),
    ("What is the Sun?", "The Sun is a star. It gives Earth light and heat."),
    ("Which planet do we live on?", "We live on Earth."),
    ("What gas do people need to breathe?", "People need oxygen to breathe."),
    ("What do trees give us?", "Trees give us oxygen, shade, wood and homes for animals."),
    ("Why do leaves fall in autumn?", "Many trees lose their leaves in autumn to save water and energy in winter."),
    ("What is ice?", "Ice is water that has frozen and become solid."),
    ("What happens when water boils?", "When water boils, it turns into steam."),
    ("What is electricity?", "Electricity is a form of energy that can power lights, machines and computers."),
    ("What is a magnet?", "A magnet is an object that can pull some metals towards it."),
    ("How do birds fly?", "Birds fly by moving their wings to push air down and lift their bodies up."),
    ("What does a doctor do?", "A doctor helps people with health problems and illness."),
    ("What does a teacher do?", "A teacher helps students learn new things."),
    ("What does a farmer do?", "A farmer grows food or keeps animals for food."),
    ("What does an engineer do?", "An engineer designs and builds machines, buildings, roads and systems."),
]
for question, answer in science:
    add(question, answer, "science")

# English help.
english = [
    ("What does happy mean?", "Happy means feeling pleased or glad."),
    ("What does sad mean?", "Sad means feeling unhappy."),
    ("What does fast mean?", "Fast means moving quickly."),
    ("What does slow mean?", "Slow means moving with little speed."),
    ("What does big mean?", "Big means large in size."),
    ("What does small mean?", "Small means little in size."),
    ("What is the past tense of eat?", "The past tense of eat is ate."),
    ("What is the past tense of drink?", "The past tense of drink is drank."),
    ("What is the past tense of buy?", "The past tense of buy is bought."),
    ("What is the past tense of think?", "The past tense of think is thought."),
    ("Correct this sentence: He go to work", "Correct sentence: He goes to work."),
    ("Correct this sentence: They was happy", "Correct sentence: They were happy."),
    ("Correct this sentence: I have went home", "Correct sentence: I have gone home."),
    ("How do I write a good email?", "Use a clear subject, a polite greeting, short paragraphs, and check spelling before sending."),
    ("How can I speak English better?", "Practise speaking every day, learn useful sentences, and do not be afraid of mistakes."),
    ("What is a noun?", "A noun is a word for a person, place, thing or idea."),
    ("What is a verb?", "A verb is a word that shows an action or a state."),
    ("What is an adjective?", "An adjective is a word that describes a noun."),
]
for question, answer in english:
    add(question, answer, "english")

# Computers, AI and learning.
computing = [
    ("How do I learn Python?", "Learn variables, loops, functions and lists, then build small programs every day."),
    ("What is a website?", "A website is a collection of pages people can open in a browser."),
    ("What is the internet?", "The internet is a network that connects computers around the world."),
    ("What is a browser?", "A browser is a program for opening and using websites."),
    ("What is a file?", "A file is saved information on a computer, such as text, a picture or a program."),
    ("What is a folder?", "A folder is a place on a computer where files are kept together."),
    ("What is a password?", "A password is a secret word or code used to protect an account."),
    ("Why should I use a strong password?", "A strong password makes it harder for other people to enter your account."),
    ("What is a neural network?", "A neural network is a computer model made of layers of numbers that learn patterns from data."),
    ("What is attention in AI?", "Attention helps a model decide which earlier tokens are most important."),
    ("What is validation loss?", "Validation loss measures how well a model predicts examples it did not train on."),
    ("What is a checkpoint?", "A checkpoint is a saved copy of a model at one point in training."),
    ("Why do we test a model?", "We test a model to see how well it answers questions it has not memorised."),
    ("What is a subscription?", "A subscription is a regular payment to use a service."),
    ("How can I focus better?", "Remove distractions, work on one task, take short breaks, and sleep well."),
    ("How can I remember new words?", "Use new words in sentences, repeat them over several days, and test yourself."),
]
for question, answer in computing:
    add(question, answer, "computing")

# Everyday life, money, food and planning.
everyday = [
    ("I am sad", "I am sorry you feel sad. Talk to someone you trust, rest, and get help if it continues."),
    ("I am happy", "I am glad you are happy. What made you happy today?"),
    ("I am hungry", "You could eat a simple meal with protein, vegetables and water."),
    ("Give me one healthy habit", "Walk every day. It is simple and good for your body and mind."),
    ("How do I make a cup of coffee?", "Add coffee to hot water, wait a short time, then add milk or sugar if you like."),
    ("How do I boil an egg?", "Put the egg in boiling water for about ten minutes, then cool it in cold water."),
    ("What is a budget?", "A budget is a plan for how to use your money."),
    ("Why is saving money important?", "Saving money helps you pay for emergencies and future goals."),
    ("What is a bank?", "A bank is a business that keeps money safe and helps people pay and borrow."),
    ("How can I plan a journey?", "Choose where to go, check transport times, plan the cost, and leave extra time."),
    ("What should I take on a train journey?", "Take your ticket, phone, charger, water and anything you need for the trip."),
    ("How can I sleep better?", "Go to bed at a regular time, avoid bright screens before bed, and keep the room dark and quiet."),
    ("How can I be more organised?", "Write tasks in one list, do the most important task first, and check the list every day."),
    ("Give me a short story idea", "A young inventor builds a small robot that learns to help people in his town."),
    ("Tell me a kind sentence", "You are learning step by step, and every small step counts."),
    ("What can I do when I feel stressed?", "Breathe slowly, take a walk, drink water, and talk to someone you trust."),
    ("How do I start a small business?", "Find a real problem, test a simple solution, keep costs low, and listen to customers."),
    ("What is a customer?", "A customer is a person who buys or uses a product or service."),
    ("Why do people pay for subscriptions?", "People pay for subscriptions when a service is useful and saves them time."),
    ("How can I improve my work?", "Ask for feedback, practise the weak parts, and improve one small thing at a time."),
]
for question, answer in everyday:
    add(question, answer, "everyday")

# Conversation.
conversation = [
    ("Good morning", "Good morning. How can I help you today?"),
    ("Good evening", "Good evening. What would you like to talk about?"),
    ("What is your favourite colour?", "I do not have a favourite colour, but many people like blue."),
    ("Do you like music?", "I cannot hear music, but I can talk about songs and singers."),
    ("Can you tell me a joke?", "Why did the book go to the doctor? Because it had too many problems."),
    ("Can you help me study?", "Yes. Tell me the subject, and we will learn it step by step."),
    ("Can you help me write?", "Yes. Tell me what you want to write and who will read it."),
    ("I need an idea", "Tell me the topic, and I will help you find a good idea."),
    ("That is interesting", "I am glad you think so. Would you like to learn more?"),
    ("Please repeat that", "Of course. I will say it again in simpler words."),
    ("Sorry", "No problem. How can I help you?"),
    ("See you later", "See you later. Take care."),
]
for question, answer in conversation:
    add(question, answer, "conversation")

# Remove exact duplicates while keeping the category counts honest.
unique_examples = []
seen = set()
for question, answer, category in examples:
    key = (question, answer)
    if key not in seen:
        seen.add(key)
        unique_examples.append((question, answer, category))

# Shuffle with a fixed seed. Every run makes the same mixed order,
# so training and validation both contain many topics.
random.Random(42).shuffle(unique_examples)

with open("chat_data_v4.txt", "w", encoding="utf-8") as file:
    for question, answer, category in unique_examples:
        file.write(f"User: {question}\n")
        file.write(f"Assistant: {answer}\n\n")

text = open("chat_data_v4.txt", "r", encoding="utf-8").read()
maths_count = sum(1 for _, _, category in unique_examples if category == "maths")
maths_percent = 100 * maths_count / len(unique_examples)

print("Stage 2 balanced dataset v4 created: chat_data_v4.txt")
print("Examples:", len(unique_examples))
print("Characters:", len(text))
print("Vocabulary size:", len(set(text)))
print("Old maths examples in dataset v2:", len(old_maths))
print("Maths examples kept in dataset v4:", maths_count)
print(f"Maths percentage: {maths_percent:.1f}%")
print("Dataset v3 had 983 examples, with too much repeated maths.")
print("Dataset v4 is shuffled, so training and validation both contain mixed topics.")
