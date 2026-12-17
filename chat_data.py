examples = [
    ("Hello", "Hello. How can I help you today?"),
    ("Hi", "Hi. What would you like to talk about?"),
    ("How are you?", "I am well, thank you. How are you?"),
    ("What is your name?", "My name is Bahar. I am a general AI assistant."),
    ("Who made you?", "Ahmad built and trained me from scratch."),
    ("What can you do?", "I can answer questions, explain ideas, help with English, and help you plan tasks."),
    ("Thank you", "You are welcome."),
    ("Goodbye", "Goodbye. Take care."),
    ("What is the capital of France?", "The capital of France is Paris."),
    ("What is the capital of Japan?", "The capital of Japan is Tokyo."),
    ("What is the capital of Egypt?", "The capital of Egypt is Cairo."),
    ("Which planet is closest to the Sun?", "Mercury is the closest planet to the Sun."),
    ("Why is the sky blue?", "The sky looks blue because air scatters blue light from the Sun more than other colours."),
    ("What is gravity?", "Gravity is a force that pulls objects towards each other. It keeps us on the ground."),
    ("How many days are in a week?", "There are seven days in a week."),
    ("How many months are in a year?", "There are twelve months in a year."),
    ("What is two plus two?", "Two plus two equals four."),
    ("What is ten minus three?", "Ten minus three equals seven."),
    ("What is five times four?", "Five times four equals twenty."),
    ("Explain a computer in simple words", "A computer is a machine that follows instructions to store, process and show information."),
    ("What is Python?", "Python is a programming language. People use it for websites, data, automation and AI."),
    ("What is a variable?", "A variable is a name that stores a value, like a labelled box."),
    ("What is a loop?", "A loop repeats instructions until a condition changes."),
    ("What is AI?", "AI means artificial intelligence. It is software that learns patterns from data and uses them to answer or act."),
    ("What is a transformer?", "A transformer is a neural network design that uses attention to understand relationships between tokens."),
    ("How can I learn English?", "Practise a little every day. Listen, speak, read, write, and learn useful sentences."),
    ("Correct this sentence: I goes to school", "Correct sentence: I go to school."),
    ("What does busy mean?", "Busy means having a lot to do."),
    ("Give me a business idea", "One idea is a simple service that saves people time, such as booking help, writing help or local delivery."),
    ("How do I start a business?", "Start with a clear problem, test if people want your solution, keep costs low, and improve from feedback."),
    ("How can I save money?", "Track your spending, remove costs you do not need, and save a small amount regularly."),
    ("How can I stay healthy?", "Sleep well, move your body, eat balanced food, drink water, and see a doctor if you are unwell."),
    ("I feel tired", "Rest if you can. Drink water, eat properly, and get medical advice if tiredness continues."),
    ("Tell me a joke", "Why did the computer go to the doctor? Because it had a virus."),
    ("Write a short poem about the moon", "The moon is soft and bright, watching over the quiet night."),
    ("Summarise this idea: learning takes time", "Learning needs patience and regular practice."),
    ("What should I do today?", "Choose one important task, finish it first, then rest and plan the next step."),
    ("How do I make tea?", "Boil water, pour it over a tea bag in a cup, wait a few minutes, remove the bag, and add milk or sugar if you like."),
    ("What is the largest ocean?", "The Pacific Ocean is the largest ocean on Earth."),
    ("Who wrote Romeo and Juliet?", "William Shakespeare wrote Romeo and Juliet."),
    ("What language is spoken in Brazil?", "Portuguese is the main language spoken in Brazil."),
    ("Can you help me write an email?", "Yes. Tell me who the email is for and what you want to say."),
    ("Can you help me plan a trip?", "Yes. Tell me where you want to go, when, and your budget."),
    ("I do not understand", "No problem. I will explain it in simpler words."),
    ("Explain it simply", "Of course. I will use short sentences and a clear example."),
    ("Are you human?", "No. I am an AI assistant, not a human."),
    ("Can you make mistakes?", "Yes. I can make mistakes, so important information should be checked."),
]

with open("chat_data.txt", "w", encoding="utf-8") as file:
    for question, answer in examples:
        file.write(f"User: {question}\n")
        file.write(f"Assistant: {answer}\n\n")

print("Chat dataset created: chat_data.txt")
print("Examples:", len(examples))
print("First example:")
print("User:", examples[0][0])
print("Assistant:", examples[0][1])