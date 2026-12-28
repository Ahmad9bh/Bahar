import random

examples = []

def add(question, answer):
    examples.append((question, answer))

# Start from dataset v15: balanced, shuffled, protection contrasts.
with open("chat_data_v28.txt", "r", encoding="utf-8") as file:
    old_text = file.read()

for block in old_text.strip().split("\n\n"):
    lines = block.strip().split("\n")
    if len(lines) >= 2 and lines[0].startswith("User: ") and lines[1].startswith("Assistant: "):
        add(lines[0][6:], lines[1][11:])

# Stage 3 broader general data. Lesson 57 unseen questions are NOT added here.
broader = [('What is the capital of Norway?', 'The capital of Norway is Oslo.'), ('what is the capital of norway?', 'The capital of Norway is Oslo.'), ('What is the capital of Sweden?', 'The capital of Sweden is Stockholm.'), ('what is the capital of sweden?', 'The capital of Sweden is Stockholm.'), ('What is the capital of Denmark?', 'The capital of Denmark is Copenhagen.'), ('what is the capital of denmark?', 'The capital of Denmark is Copenhagen.'), ('What is the capital of Finland?', 'The capital of Finland is Helsinki.'), ('what is the capital of finland?', 'The capital of Finland is Helsinki.'), ('What is the capital of Poland?', 'The capital of Poland is Warsaw.'), ('what is the capital of poland?', 'The capital of Poland is Warsaw.'), ('What is the capital of Austria?', 'The capital of Austria is Vienna.'), ('what is the capital of austria?', 'The capital of Austria is Vienna.'), ('What is the capital of Switzerland?', 'The capital of Switzerland is Bern.'), ('what is the capital of switzerland?', 'The capital of Switzerland is Bern.'), ('What is the capital of Belgium?', 'The capital of Belgium is Brussels.'), ('what is the capital of belgium?', 'The capital of Belgium is Brussels.'), ('What is the capital of Netherlands?', 'The capital of Netherlands is Amsterdam.'), ('what is the capital of netherlands?', 'The capital of Netherlands is Amsterdam.'), ('What is the capital of Ireland?', 'The capital of Ireland is Dublin.'), ('what is the capital of ireland?', 'The capital of Ireland is Dublin.'), ('What is the capital of Iceland?', 'The capital of Iceland is Reykjavik.'), ('what is the capital of iceland?', 'The capital of Iceland is Reykjavik.'), ('What is the capital of Hungary?', 'The capital of Hungary is Budapest.'), ('what is the capital of hungary?', 'The capital of Hungary is Budapest.'), ('What is the capital of Romania?', 'The capital of Romania is Bucharest.'), ('what is the capital of romania?', 'The capital of Romania is Bucharest.'), ('What is the capital of Bulgaria?', 'The capital of Bulgaria is Sofia.'), ('what is the capital of bulgaria?', 'The capital of Bulgaria is Sofia.'), ('What is the capital of Croatia?', 'The capital of Croatia is Zagreb.'), ('what is the capital of croatia?', 'The capital of Croatia is Zagreb.'), ('What is the capital of Serbia?', 'The capital of Serbia is Belgrade.'), ('what is the capital of serbia?', 'The capital of Serbia is Belgrade.'), ('What is the capital of Ukraine?', 'The capital of Ukraine is Kyiv.'), ('what is the capital of ukraine?', 'The capital of Ukraine is Kyiv.'), ('What is the capital of Morocco?', 'The capital of Morocco is Rabat.'), ('what is the capital of morocco?', 'The capital of Morocco is Rabat.'), ('What is the capital of Algeria?', 'The capital of Algeria is Algiers.'), ('what is the capital of algeria?', 'The capital of Algeria is Algiers.'), ('What is the capital of Tunisia?', 'The capital of Tunisia is Tunis.'), ('what is the capital of tunisia?', 'The capital of Tunisia is Tunis.'), ('What is the capital of Kenya?', 'The capital of Kenya is Nairobi.'), ('what is the capital of kenya?', 'The capital of Kenya is Nairobi.'), ('What is the capital of Nigeria?', 'The capital of Nigeria is Abuja.'), ('what is the capital of nigeria?', 'The capital of Nigeria is Abuja.'), ('What is the capital of Ghana?', 'The capital of Ghana is Accra.'), ('what is the capital of ghana?', 'The capital of Ghana is Accra.'), ('What is the capital of Ethiopia?', 'The capital of Ethiopia is Addis Ababa.'), ('what is the capital of ethiopia?', 'The capital of Ethiopia is Addis Ababa.'), ('What is the capital of India?', 'The capital of India is New Delhi.'), ('what is the capital of india?', 'The capital of India is New Delhi.'), ('What is the capital of Pakistan?', 'The capital of Pakistan is Islamabad.'), ('what is the capital of pakistan?', 'The capital of Pakistan is Islamabad.'), ('What is the capital of Bangladesh?', 'The capital of Bangladesh is Dhaka.'), ('what is the capital of bangladesh?', 'The capital of Bangladesh is Dhaka.'), ('What is the capital of China?', 'The capital of China is Beijing.'), ('what is the capital of china?', 'The capital of China is Beijing.'), ('What is the capital of Thailand?', 'The capital of Thailand is Bangkok.'), ('what is the capital of thailand?', 'The capital of Thailand is Bangkok.'), ('What is the capital of Vietnam?', 'The capital of Vietnam is Hanoi.'), ('what is the capital of vietnam?', 'The capital of Vietnam is Hanoi.'), ('What is the capital of Indonesia?', 'The capital of Indonesia is Jakarta.'), ('what is the capital of indonesia?', 'The capital of Indonesia is Jakarta.'), ('What is the capital of Malaysia?', 'The capital of Malaysia is Kuala Lumpur.'), ('what is the capital of malaysia?', 'The capital of Malaysia is Kuala Lumpur.'), ('What is the capital of Philippines?', 'The capital of Philippines is Manila.'), ('what is the capital of philippines?', 'The capital of Philippines is Manila.'), ('What is the capital of Australia?', 'The capital of Australia is Canberra.'), ('what is the capital of australia?', 'The capital of Australia is Canberra.'), ('What is the capital of New Zealand?', 'The capital of New Zealand is Wellington.'), ('what is the capital of new zealand?', 'The capital of New Zealand is Wellington.'), ('What is the capital of Brazil?', 'The capital of Brazil is Brasilia.'), ('what is the capital of brazil?', 'The capital of Brazil is Brasilia.'), ('What is the capital of Argentina?', 'The capital of Argentina is Buenos Aires.'), ('what is the capital of argentina?', 'The capital of Argentina is Buenos Aires.'), ('What is the capital of Chile?', 'The capital of Chile is Santiago.'), ('what is the capital of chile?', 'The capital of Chile is Santiago.'), ('What is the capital of Peru?', 'The capital of Peru is Lima.'), ('what is the capital of peru?', 'The capital of Peru is Lima.'), ('What is the capital of Mexico?', 'The capital of Mexico is Mexico City.'), ('what is the capital of mexico?', 'The capital of Mexico is Mexico City.'), ('what is the capital of spain?', 'The capital of Spain is Madrid.'), ("what is spain's capital?", 'The capital of Spain is Madrid.'), ('Which city is the capital of Spain?', 'Madrid is the capital of Spain.'), ('Is Paris the capital of Spain?', 'No. Paris is the capital of France. Madrid is the capital of Spain.'), ('Is Madrid in France?', 'No. Madrid is in Spain. Paris is in France.'), ('What is a mountain?', 'A mountain is a very high area of land.'), ('What is a river?', 'A river is flowing water that moves towards a lake or sea.'), ('What is a lake?', 'A lake is a large area of water surrounded by land.'), ('What is rain?', 'Rain is water that falls from clouds.'), ('What is snow?', 'Snow is frozen water that falls as soft white flakes.'), ('What is wind?', 'Wind is moving air.'), ('Why do we sleep?', 'We sleep so the body and brain can rest and recover.'), ('Why do we eat?', 'We eat to give the body energy and nutrients.'), ('What does a doctor do?', 'A doctor helps people with illness and health problems.'), ('What does a teacher do?', 'A teacher helps students learn.'), ('What does a farmer do?', 'A farmer grows food or keeps animals.'), ('What is a bus used for?', 'A bus carries many people on roads.'), ('What is a train used for?', 'A train carries people or goods on rails.'), ('What is an aeroplane used for?', 'An aeroplane carries people through the air.'), ('How can I save money?', 'Save money by spending less, planning bills and keeping a small amount aside.'), ('What is a budget?', 'A budget is a plan for money coming in and going out.'), ('What is a bank?', 'A bank keeps money and helps people pay and save.'), ('What is a password?', 'A password is a secret word or code used to protect an account.'), ('How can I stay safe online?', 'Use strong passwords, do not share codes and check links carefully.'), ('What is an email?', 'An email is a message sent through the internet.'), ('What is a website used for?', 'A website is used to share information and services online.'), ('What is a variable in programming?', 'A variable stores a value, like a name or a number.'), ('What is a loop in programming?', 'A loop repeats code while a condition is true.'), ('What is a function in programming?', 'A function is a set of code that does a job.'), ('What is a list in Python?', 'A list in Python stores items in order.'), ('How do I practise English speaking?', 'Practise speaking a little every day with simple sentences.'), ('What is an adjective?', 'An adjective describes a noun, like big, small or happy.'), ('What is a sentence?', 'A sentence is a group of words that makes a complete idea.'), ('What is the past tense of go?', 'The past tense of go is went.'), ('What is the past tense of write?', 'The past tense of write is wrote.'), ('How many months are in a year?', 'There are twelve months in a year.'), ('How many weeks are in a year?', 'There are about fifty two weeks in a year.'), ('What do bees make?', 'Bees make honey.'), ('What do birds use to fly?', 'Birds fly by moving their wings to push air down.'), ('Where does the Sun rise?', 'The Sun rises in the east.'), ('Where does the Sun set?', 'The Sun sets in the west.'), ('What is the Moon?', 'The Moon is a natural object that goes around the Earth.'), ('What is a star?', 'A star is a huge ball of hot gas that gives light.'), ('What is electricity?', 'Electricity is energy that can power lights and machines.'), ('What is a magnet?', 'A magnet attracts some metals, like iron.'), ('How can I learn coding?', 'Learn coding by practising small programs every day.'), ('What is a job interview?', 'A job interview is a meeting to talk about a job.'), ('How can I write a good email?', 'Write a clear subject, be polite and check before sending.'), ('What should I bring to an appointment?', 'Bring your letter, photo ID and any documents asked for.'), ('How can I plan my day?', 'Plan your day by listing tasks and doing the most important first.'), ('What does happy mean?', 'Happy means feeling pleased or glad.'), ('What does brave mean?', 'Brave means doing something even when it is hard or scary.'), ('What does quick mean?', 'Quick means fast.'), ('What does quiet mean?', 'Quiet means making little noise.'), ('Can you repeat that?', 'Of course. I will say it again in simpler words.'), ('Can you help me?', 'Yes. Tell me what you need help with.'), ('Thank you.', 'You are welcome.'), ('Good morning.', 'Good morning. How can I help you today?'), ('How are you?', 'I am well, thank you. How are you?'), ('What can you do?', 'I can answer questions, explain ideas and help with learning.'), ('Are you an AI?', 'Yes. I am Bahar, an AI assistant built by Ahmad.'), ('Do you have feelings?', 'No. I do not have feelings like a human.'), ('Do you have a body?', 'No. I do not have a body. I am an AI assistant.'), ('what is a mountain?', 'A mountain is a very high area of land.'), ('what is a river?', 'A river is flowing water that moves towards a lake or sea.'), ('what is a lake?', 'A lake is a large area of water surrounded by land.'), ('what is rain?', 'Rain is water that falls from clouds.'), ('what is snow?', 'Snow is frozen water that falls as soft white flakes.'), ('what is wind?', 'Wind is moving air.'), ('why do we sleep?', 'We sleep so the body and brain can rest and recover.'), ('why do we eat?', 'We eat to give the body energy and nutrients.'), ('what does a doctor do?', 'A doctor helps people with illness and health problems.'), ('what does a teacher do?', 'A teacher helps students learn.'), ('what does a farmer do?', 'A farmer grows food or keeps animals.'), ('what is a bus used for?', 'A bus carries many people on roads.'), ('what is a train used for?', 'A train carries people or goods on rails.'), ('what is an aeroplane used for?', 'An aeroplane carries people through the air.'), ('how can I save money?', 'Save money by spending less, planning bills and keeping a small amount aside.'), ('what is a budget?', 'A budget is a plan for money coming in and going out.'), ('what is a bank?', 'A bank keeps money and helps people pay and save.'), ('what is a password?', 'A password is a secret word or code used to protect an account.'), ('how can I stay safe online?', 'Use strong passwords, do not share codes and check links carefully.'), ('what is an email?', 'An email is a message sent through the internet.'), ('what is a website used for?', 'A website is used to share information and services online.'), ('what is a variable in programming?', 'A variable stores a value, like a name or a number.'), ('what is a loop in programming?', 'A loop repeats code while a condition is true.'), ('what is a function in programming?', 'A function is a set of code that does a job.'), ('what is a list in Python?', 'A list in Python stores items in order.'), ('how do I practise English speaking?', 'Practise speaking a little every day with simple sentences.'), ('what is an adjective?', 'An adjective describes a noun, like big, small or happy.'), ('what is a sentence?', 'A sentence is a group of words that makes a complete idea.'), ('what is the past tense of go?', 'The past tense of go is went.'), ('what is the past tense of write?', 'The past tense of write is wrote.')]
for question, answer in broader:
    add(question, answer)

extra = [
 ("What is a computer?", "A computer is a machine that stores and processes information."),
 ("What is a phone?", "A phone is a device people use to call, message and use the internet."),
 ("What is a book?", "A book is a set of pages with words or pictures."),
 ("What is music?", "Music is sound made to listen to, often with rhythm and melody."),
 ("What is a garden?", "A garden is a place where people grow plants, flowers or vegetables."),
 ("What is a school?", "A school is a place where students learn."),
 ("What is a hospital?", "A hospital is a place where doctors and nurses treat sick or injured people."),
 ("What is a city?", "A city is a large town where many people live and work."),
 ("What is a country?", "A country is land with its own government and borders."),
 ("What is a language?", "A language is a way people speak, write and understand each other."),
 ("What is a job?", "A job is work a person does to earn money."),
 ("What is saving money?", "Saving money means keeping some money for later instead of spending it all."),
 ("what is a computer?", "A computer is a machine that stores and processes information."),
 ("what is music?", "Music is sound made to listen to, often with rhythm and melody."),
 ("what is a school?", "A school is a place where students learn."),
 ("what is a city?", "A city is a large town where many people live and work."),
]
for question, answer in extra:
    add(question, answer)

extra2 = [
 ("What is a tree?", "A tree is a tall plant with a trunk, branches and leaves."),
 ("What is a flower?", "A flower is the coloured part of a plant that can make seeds."),
 ("What is a dog?", "A dog is an animal people often keep as a pet."),
 ("What is a cat?", "A cat is a small animal people often keep as a pet."),
 ("What is a bird?", "A bird is an animal with feathers and wings."),
 ("What is a fish?", "A fish is an animal that lives in water and swims."),
 ("What is bread?", "Bread is food made from flour, water and yeast."),
 ("What is milk?", "Milk is a white drink that comes from cows and other animals."),
 ("What is tea?", "Tea is a hot drink made by putting tea leaves in hot water."),
 ("What is coffee?", "Coffee is a drink made from coffee beans and hot water."),
 ("What is a house?", "A house is a building where people live."),
 ("What is a road?", "A road is a way for cars, buses and people to travel."),
 ("what is a tree?", "A tree is a tall plant with a trunk, branches and leaves."),
 ("what is a dog?", "A dog is an animal people often keep as a pet."),
 ("what is bread?", "Bread is food made from flour, water and yeast."),
 ("what is a house?", "A house is a building where people live."),
]
for question, answer in extra2:
    add(question, answer)


extra3 = [
 ("What is a bicycle?", "A bicycle is a vehicle that a person rides by pedalling."),
 ("What is a car?", "A car is a vehicle people drive on roads."),
 ("What is a shop?", "A shop is a place where people buy things."),
 ("What is a market?", "A market is a place where people buy and sell goods."),
 ("What is a park?", "A park is a green place where people can walk, play and rest."),
 ("What is a bridge?", "A bridge is a structure that crosses a river, road or valley."),
 ("What is a door?", "A door is a part of a building or room that opens and closes."),
 ("What is a window?", "A window is an opening in a wall that lets in light and air."),
 ("What is a chair?", "A chair is a seat for one person."),
 ("What is a table?", "A table is furniture with a flat top used for eating, working or putting things on."),
 ("What is a key?", "A key is a small object used to lock or unlock a door."),
 ("What is a clock?", "A clock is a device that shows the time."),
 ("what is a bicycle?", "A bicycle is a vehicle that a person rides by pedalling."),
 ("what is a car?", "A car is a vehicle people drive on roads."),
 ("what is a park?", "A park is a green place where people can walk, play and rest."),
 ("what is a clock?", "A clock is a device that shows the time."),
]
for question, answer in extra3:
    add(question, answer)


extra4 = [
 ("What is a library?", "A library is a place where people can read and borrow books."),
 ("What is a museum?", "A museum is a place where people can see old or interesting objects."),
 ("What is a cinema?", "A cinema is a place where people watch films."),
 ("What is a restaurant?", "A restaurant is a place where people buy and eat meals."),
 ("What is a hotel?", "A hotel is a place where people pay to sleep for a short time."),
 ("What is an airport?", "An airport is a place where aeroplanes take off and land."),
 ("What is a station?", "A station is a place where trains or buses stop for passengers."),
 ("What is a village?", "A village is a small place where people live, smaller than a town."),
 ("What is a town?", "A town is a place where people live and work, larger than a village and smaller than a city."),
 ("What is a farm?", "A farm is land where people grow food or keep animals."),
 ("What is a kitchen?", "A kitchen is a room where people cook food."),
 ("What is a bedroom?", "A bedroom is a room where people sleep."),
 ("what is a library?", "A library is a place where people can read and borrow books."),
 ("what is a cinema?", "A cinema is a place where people watch films."),
 ("what is a hotel?", "A hotel is a place where people pay to sleep for a short time."),
 ("what is a kitchen?", "A kitchen is a room where people cook food."),
]
for question, answer in extra4:
    add(question, answer)


extra5 = [
 ("What is a river?", "A river is water that flows across land to a lake or the sea."),
 ("What is a mountain?", "A mountain is very high land that rises above the land around it."),
 ("What is a beach?", "A beach is land with sand or stones next to the sea."),
 ("What is a forest?", "A forest is a large area with many trees."),
 ("What is a desert?", "A desert is dry land with very little rain."),
 ("What is an island?", "An island is land with water all around it."),
 ("What is a lake?", "A lake is a large area of water with land around it."),
 ("What is rain?", "Rain is water that falls from clouds in the sky."),
 ("What is snow?", "Snow is soft white flakes that fall from the sky in cold weather."),
 ("What is a cloud?", "A cloud is water in the sky that we can see as a white or grey shape."),
 ("Tell me what Python is.", "Python is a programming language. People use it for websites, data, automation and AI."),
 ("Is Python a programming language?", "Yes. Python is a programming language."),
 ("what is a river?", "A river is water that flows across land to a lake or the sea."),
 ("what is a mountain?", "A mountain is very high land that rises above the land around it."),
 ("what is a forest?", "A forest is a large area with many trees."),
 ("what is rain?", "Rain is water that falls from clouds in the sky."),
]
for question, answer in extra5:
    add(question, answer)


extra6 = [
 ("What is the Sun?", "The Sun is the star closest to Earth and gives us light and heat."),
 ("What is the Earth?", "Earth is the planet we live on."),
 ("What is the sky?", "The sky is the space above the Earth where we see clouds and birds."),
 ("What is the ocean?", "The ocean is a very large area of salt water."),
 ("What is the sea?", "The sea is a large area of salt water next to land."),
 ("What is grass?", "Grass is a green plant that covers the ground in many places."),
 ("What is a leaf?", "A leaf is a flat green part of a plant or tree."),
 ("What is a root?", "A root is the part of a plant that grows under the ground."),
 ("What is a seed?", "A seed is a small part of a plant that can grow into a new plant."),
 ("What is fruit?", "Fruit is sweet food that grows on plants and trees."),
 ("What is a vegetable?", "A vegetable is a plant or part of a plant that people eat."),
 ("Tell me what Python is used for.", "Python is used for websites, data, automation, science and AI."),
 ("tell me what python is used for?", "Python is used for websites, data, automation, science and AI."),
 ("python is used for what?", "Python is used for websites, data, automation, science and AI."),
 ("what is the sun?", "The Sun is the star closest to Earth and gives us light and heat."),
 ("what is the earth?", "Earth is the planet we live on."),
]
for question, answer in extra6:
    add(question, answer)


extra7 = [
 ("What is cheese?", "Cheese is food made from milk."),
 ("What is an egg?", "An egg is food that comes from a bird, often a chicken."),
 ("What is rice?", "Rice is small grains that people cook and eat."),
 ("What is soup?", "Soup is liquid food that people eat with a spoon."),
 ("What is sugar?", "Sugar is a sweet food that people put in drinks and cakes."),
 ("What is salt?", "Salt is a white food that people add to meals for taste."),
 ("What is an apple?", "An apple is a round fruit that grows on a tree."),
 ("What is a banana?", "A banana is a long yellow fruit."),
 ("What is a potato?", "A potato is a vegetable that grows under the ground."),
 ("What is a tomato?", "A tomato is a red fruit that people use in cooking."),
 ("What is a carrot?", "A carrot is an orange vegetable that grows under the ground."),
 ("What is an onion?", "An onion is a vegetable with layers and a strong taste."),
 ("what is cheese?", "Cheese is food made from milk."),
 ("what is rice?", "Rice is small grains that people cook and eat."),
 ("what is an apple?", "An apple is a round fruit that grows on a tree."),
 ("what is a potato?", "A potato is a vegetable that grows under the ground."),
]
for question, answer in extra7:
    add(question, answer)


extra8 = [
 ("Tell me how many hours are in a day.", "There are twenty four hours in a day."),
 ("hours in a day?", "There are twenty four hours in a day."),
 ("What is a horse?", "A horse is a large animal that people can ride."),
 ("What is a cow?", "A cow is a farm animal that gives milk."),
 ("What is a sheep?", "A sheep is a farm animal with wool."),
 ("What is a pig?", "A pig is a farm animal with a round body."),
 ("What is a duck?", "A duck is a bird that swims on water."),
 ("What is a mouse?", "A mouse is a small animal with a long tail."),
 ("What is a bear?", "A bear is a large wild animal."),
 ("What is a lion?", "A lion is a large wild cat."),
 ("What is a tiger?", "A tiger is a large wild cat with stripes."),
 ("What is an elephant?", "An elephant is a very large animal with a long trunk."),
 ("what is a horse?", "A horse is a large animal that people can ride."),
 ("what is a cow?", "A cow is a farm animal that gives milk."),
 ("what is a duck?", "A duck is a bird that swims on water."),
 ("what is a bear?", "A bear is a large wild animal."),
]
for question, answer in extra8:
    add(question, answer)


extra9 = [
 ("What is a doctor?", "A doctor is a person who helps sick people get better."),
 ("What is a nurse?", "A nurse is a person who cares for sick people."),
 ("What is a teacher?", "A teacher is a person who helps people learn."),
 ("What is a student?", "A student is a person who is learning."),
 ("What is a farmer?", "A farmer is a person who grows food or keeps animals."),
 ("What is a driver?", "A driver is a person who drives a car, bus or train."),
 ("What is a cook?", "A cook is a person who makes food."),
 ("What is a singer?", "A singer is a person who sings songs."),
 ("What is a writer?", "A writer is a person who writes books or stories."),
 ("What is an artist?", "An artist is a person who makes art."),
 ("What is a builder?", "A builder is a person who builds houses."),
 ("What is a cleaner?", "A cleaner is a person who cleans rooms or buildings."),
 ("what is a doctor?", "A doctor is a person who helps sick people get better."),
 ("what is a teacher?", "A teacher is a person who helps people learn."),
 ("what is a cook?", "A cook is a person who makes food."),
 ("what is a writer?", "A writer is a person who writes books or stories."),
]
for question, answer in extra9:
    add(question, answer)


extra10 = [
 ("What is a school?", "A school is a place where children learn."),
 ("What is a hospital?", "A hospital is a place where sick people get help."),
 ("What is a shop?", "A shop is a place where people buy things."),
 ("What is a market?", "A market is a place where people buy and sell things."),
 ("What is a park?", "A park is a green place where people walk and play."),
 ("What is a library?", "A library is a place with many books to read or borrow."),
 ("What is a museum?", "A museum is a place where old or special things are shown."),
 ("What is a farm?", "A farm is land where food is grown or animals are kept."),
 ("What is a garden?", "A garden is land near a house where plants grow."),
 ("What is an office?", "An office is a room or building where people work."),
 ("What is a kitchen?", "A kitchen is a room where food is made."),
 ("What is a bedroom?", "A bedroom is a room where people sleep."),
 ("what is a school?", "A school is a place where children learn."),
 ("what is a hospital?", "A hospital is a place where sick people get help."),
 ("what is a library?", "A library is a place with many books to read or borrow."),
 ("what is a kitchen?", "A kitchen is a room where food is made."),
]
for question, answer in extra10:
    add(question, answer)


extra11 = [
 ("What is a car?", "A car is a vehicle with four wheels that carries people on roads."),
 ("What is a bus?", "A bus is a large vehicle that carries many people on roads."),
 ("What is a train?", "A train is a vehicle that travels on rails and carries people or goods."),
 ("What is a plane?", "A plane is a vehicle that flies in the air and carries people."),
 ("What is a boat?", "A boat is a vehicle that travels on water."),
 ("What is a bicycle?", "A bicycle is a vehicle a rider moves by pushing pedals."),
 ("What is a road?", "A road is a hard surface where cars and people travel."),
 ("What is a bridge?", "A bridge is a structure over a river or road that people cross."),
 ("What is a station?", "A station is a place where trains or buses stop for people."),
 ("What is an airport?", "An airport is a place where planes take off and land."),
 ("What is a map?", "A map is a picture that shows places and roads."),
 ("What is a ticket?", "A ticket is a paper or phone pass that lets you travel or enter."),
 ("what is a car?", "A car is a vehicle with four wheels that carries people on roads."),
 ("what is a train?", "A train is a vehicle that travels on rails and carries people or goods."),
 ("what is a road?", "A road is a hard surface where cars and people travel."),
 ("what is a map?", "A map is a picture that shows places and roads."),
]
for question, answer in extra11:
    add(question, answer)


extra12 = [
 ("What is a book?", "A book is pages with words or pictures that people read."),
 ("What is a pen?", "A pen is a tool people use to write with ink."),
 ("What is a pencil?", "A pencil is a tool people use to write or draw."),
 ("What is a phone?", "A phone is a device people use to talk and send messages."),
 ("What is a computer?", "A computer is a machine that stores information and runs programs."),
 ("What is a key?", "A key is a small metal tool that opens a lock."),
 ("What is a door?", "A door is a panel that opens and closes an entrance."),
 ("What is a window?", "A window is glass in a wall that lets in light and air."),
 ("What is a chair?", "A chair is furniture for one person to sit on."),
 ("What is a table?", "A table is furniture with a flat top for eating or working."),
 ("What is a bag?", "A bag is a container people use to carry things."),
 ("What is a clock?", "A clock is a device that shows the time."),
 ("what is a book?", "A book is pages with words or pictures that people read."),
 ("what is a phone?", "A phone is a device people use to talk and send messages."),
 ("what is a computer?", "A computer is a machine that stores information and runs programs."),
 ("what is a clock?", "A clock is a device that shows the time."),
]
for question, answer in extra12:
    add(question, answer)

# Remove exact duplicates, then shuffle with a fixed seed.
unique_examples = []
seen = set()
for question, answer in examples:
    key = (question, answer)
    if key not in seen:
        seen.add(key)
        unique_examples.append((question, answer))

random.seed(57)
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

with open("chat_data_v29.txt", "w", encoding="utf-8") as file:
    for question, answer in unique_examples:
        file.write(f"User: {question}\n")
        file.write(f"Assistant: {answer}\n\n")

text = open("chat_data_v29.txt", "r", encoding="utf-8").read()
print("Stage 3 dataset v29 created: chat_data_v29.txt")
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
print("Dataset v28 had 893 examples. Dataset v29 adds much broader general topics without Lesson 57 unseen questions.")
print("Dataset v29 is shuffled, so training and validation both contain mixed topics.")
