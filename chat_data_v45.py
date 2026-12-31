import random

examples = []

def add(question, answer):
    examples.append((question, answer))

# Start from dataset v15: balanced, shuffled, protection contrasts.
with open("chat_data_v44.txt", "r", encoding="utf-8") as file:
    old_text = file.read()

for block in old_text.strip().split("\n\n"):
    lines = block.strip().split("\n")
    if len(lines) >= 2 and lines[0].startswith("User: ") and lines[1].startswith("Assistant: "):
        add(lines[0][6:], lines[1][11:])

# Stage 3 broader general data. Lesson 57 unseen questions are NOT added here.
broader = [('What is a school?', 'A school is a place where students learn.'), ('What is a hospital?', 'A hospital is a place where sick and injured people get care.'), ('What is a shop?', 'A shop is a place where people buy things.'), ('What is a market?', 'A market is a place where people buy and sell things.'), ('What is a library?', 'A library is a place where people can read and borrow books.'), ('What is a park?', 'A park is a place where people can walk, play and rest.'), ('What is a museum?', 'A museum is a place where people can see old and interesting things.'), ('What is a farm?', 'A farm is a place where people grow food or keep animals.'), ('What is a bank?', 'A bank is a place where people keep and borrow money.'), ('What is a hotel?', 'A hotel is a place where travellers can sleep for a short time.'), ('What is a restaurant?', 'A restaurant is a place where people buy and eat meals.'), ('What is an office?', 'An office is a place where people work at desks.'), ('what is a school?', 'A school is a place where students learn.'), ('what is a hospital?', 'A hospital is a place where sick and injured people get care.')]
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


extra13 = [
 ("What is a coat?", "A coat is clothing people wear to stay warm outside."),
 ("What is a hat?", "A hat is clothing people wear on the head."),
 ("What is a shoe?", "A shoe is clothing people wear on the foot."),
 ("What is a shirt?", "A shirt is clothing people wear on the upper body."),
 ("What is a dress?", "A dress is clothing with a top and skirt together."),
 ("What is a bag?", "A bag is a container people use to carry things."),
 ("What is money?", "Money is coins and notes people use to buy things."),
 ("What is a price?", "A price is how much money something costs."),
 ("What is a plan?", "A plan is an idea for what to do and when to do it."),
 ("What is a budget?", "A budget is a plan for how to use your money."),
 ("What is a goal?", "A goal is something a person wants to achieve."),
 ("What is a habit?", "A habit is something a person does often."),
 ("what is a coat?", "A coat is clothing people wear to stay warm outside."),
 ("what is money?", "Money is coins and notes people use to buy things."),
 ("what is a plan?", "A plan is an idea for what to do and when to do it."),
 ("what is a goal?", "A goal is something a person wants to achieve."),
]
for question, answer in extra13:
    add(question, answer)


extra14 = [
 ("What is a morning?", "Morning is the early part of the day after sunrise."),
 ("What is an evening?", "Evening is the part of the day before night."),
 ("What is a night?", "Night is the dark part of the day when the Sun is not visible."),
 ("What is a week?", "A week is seven days."),
 ("What is a month?", "A month is part of a year, usually about thirty days."),
 ("What is a year?", "A year is twelve months."),
 ("What is a minute?", "A minute is sixty seconds."),
 ("What is an hour?", "An hour is sixty minutes."),
 ("What is today?", "Today is the present day."),
 ("What is tomorrow?", "Tomorrow is the day after today."),
 ("What is yesterday?", "Yesterday is the day before today."),
 ("What is a birthday?", "A birthday is the day each year when a person celebrates the date they were born."),
 ("what is a morning?", "Morning is the early part of the day after sunrise."),
 ("what is a week?", "A week is seven days."),
 ("what is today?", "Today is the present day."),
 ("what is tomorrow?", "Tomorrow is the day after today."),
]
for question, answer in extra14:
    add(question, answer)


extra15 = [
 ("What is a friend?", "A friend is a person you like, trust and spend time with."),
 ("What is a family?", "A family is people who are related or live together and care for each other."),
 ("What is a child?", "A child is a young person."),
 ("What is an adult?", "An adult is a grown person."),
 ("What is a neighbour?", "A neighbour is a person who lives near you."),
 ("What is a guest?", "A guest is a person who visits your home or an event."),
 ("What is a team?", "A team is a group of people who work or play together."),
 ("What is a group?", "A group is people or things together."),
 ("What is a message?", "A message is words sent to another person."),
 ("What is a letter?", "A letter is a written message sent to a person."),
 ("What is Python used for in data?", "Python is used for websites, data, automation, science and AI."),
 ("what is python used for in data?", "Python is used for websites, data, automation, science and AI."),
 ("what is a friend?", "A friend is a person you like, trust and spend time with."),
 ("what is a family?", "A family is people who are related or live together and care for each other."),
 ("what is a team?", "A team is a group of people who work or play together."),
 ("what is a message?", "A message is words sent to another person."),
]
for question, answer in extra15:
    add(question, answer)


extra16 = [
 ("What is a school?", "A school is a place where children learn."),
 ("What is a hospital?", "A hospital is a place where sick people get care."),
 ("What is a shop?", "A shop is a place where people buy things."),
 ("What is a market?", "A market is a place where people buy and sell things."),
 ("What is a park?", "A park is an outdoor place with grass and trees."),
 ("What is a road?", "A road is a way for cars and people to travel."),
 ("What is a bridge?", "A bridge is a structure over a river or road."),
 ("What is a station?", "A station is a place where trains or buses stop."),
 ("What is an airport?", "An airport is a place where planes take off and land."),
 ("What is a library?", "A library is a place where people can read and borrow books."),
 ("What is a website for learning?", "A website is a set of pages on the internet that people open in a browser."),
 ("what is a website for learning?", "A website is a set of pages on the internet that people open in a browser."),
 ("what is a school?", "A school is a place where children learn."),
 ("what is a hospital?", "A hospital is a place where sick people get care."),
 ("what is a park?", "A park is an outdoor place with grass and trees."),
 ("what is a library?", "A library is a place where people can read and borrow books."),
]
for question, answer in extra16:
    add(question, answer)


extra17 = [
 ("What is a river?", "A river is water that flows across land to a sea or lake."),
 ("What is a mountain?", "A mountain is a very high part of land."),
 ("What is a forest?", "A forest is land with many trees."),
 ("What is a desert?", "A desert is dry land with little rain."),
 ("What is an island?", "An island is land with water all around it."),
 ("What is a lake?", "A lake is water surrounded by land."),
 ("What is a beach?", "A beach is land beside the sea or a lake."),
 ("What is a valley?", "A valley is low land between hills or mountains."),
 ("What is a village?", "A village is a small place where people live."),
 ("What is a city?", "A city is a large town where many people live and work."),
 ("what is a river?", "A river is water that flows across land to a sea or lake."),
 ("what is a mountain?", "A mountain is a very high part of land."),
 ("what is a forest?", "A forest is land with many trees."),
 ("what is an island?", "An island is land with water all around it."),
 ("what is a lake?", "A lake is water surrounded by land."),
 ("what is a city?", "A city is a large town where many people live and work."),
]
for question, answer in extra17:
    add(question, answer)


extra18 = [
 ("What is a book?", "A book is pages with words or pictures that people read."),
 ("What is a chair?", "A chair is furniture for one person to sit on."),
 ("What is a table?", "A table is furniture with a flat top."),
 ("What is a door?", "A door opens and closes to let people enter or leave."),
 ("What is a window?", "A window lets light and air into a room."),
 ("What is a key?", "A key opens or locks a door."),
 ("What is a bag?", "A bag is used to carry things."),
 ("What is a clock?", "A clock shows the time."),
 ("What is a lamp?", "A lamp gives light."),
 ("What is a bed?", "A bed is furniture people sleep in."),
 ("what is a book?", "A book is pages with words or pictures that people read."),
 ("what is a chair?", "A chair is furniture for one person to sit on."),
 ("what is a door?", "A door opens and closes to let people enter or leave."),
 ("what is a key?", "A key opens or locks a door."),
 ("what is a clock?", "A clock shows the time."),
 ("what is a lamp?", "A lamp gives light."),
]
for question, answer in extra18:
    add(question, answer)


extra19 = [
 ("What is a school?", "A school is a place where students learn."),
 ("What is a hospital?", "A hospital is a place where sick people get care."),
 ("What is a shop?", "A shop is a place where people buy things."),
 ("What is a market?", "A market is a place where people buy and sell things."),
 ("What is a park?", "A park is land with grass and trees for people to enjoy."),
 ("What is a library?", "A library is a place with books people can read or borrow."),
 ("What is a station?", "A station is a place where trains or buses stop."),
 ("What is an airport?", "An airport is a place where planes take off and land."),
 ("What is a museum?", "A museum is a place where people can see old or interesting objects."),
 ("What is a theatre?", "A theatre is a place where people watch plays or shows."),
 ("what is a school?", "A school is a place where students learn."),
 ("what is a hospital?", "A hospital is a place where sick people get care."),
 ("what is a shop?", "A shop is a place where people buy things."),
 ("what is a park?", "A park is land with grass and trees for people to enjoy."),
 ("what is a library?", "A library is a place with books people can read or borrow."),
 ("what is a station?", "A station is a place where trains or buses stop."),
]
for question, answer in extra19:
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

with open("chat_data_v45.txt", "w", encoding="utf-8") as file:
    for question, answer in unique_examples:
        file.write(f"User: {question}\n")
        file.write(f"Assistant: {answer}\n\n")

text = open("chat_data_v45.txt", "r", encoding="utf-8").read()
print("Stage 3 dataset v45 created: chat_data_v45.txt")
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
print("Dataset v44 had 1089 examples. Dataset v45 adds much broader general topics without Lesson 57 unseen questions.")
print("Dataset v45 is shuffled, so training and validation both contain mixed topics.")
