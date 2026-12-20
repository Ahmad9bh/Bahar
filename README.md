# Bahar AI

Bahar is my own general AI assistant project, built and trained from scratch.

My long-term goal is to grow Bahar in stages into a useful chat assistant that people can use through a website with accounts and subscriptions. Bahar does not use ChatGPT or another company's AI model as its brain.

## Current stage: Stage 1

Stage 1 is a small general chat model running on my computer.

- `chat_data.py` creates a small general chat dataset with 47 examples.
- `train_chat.py` trains a character-level transformer from scratch.
- `chat.py` lets me talk to Bahar in the terminal.
- `evaluate_chat.py` tests Bahar honestly with 10 questions.
- `chat_web.py` runs a local Bahar chat web page at `http://localhost:8002`.

The trained model file is `bahar_chat_model.pt` on my computer. It is not uploaded to GitHub yet.

## Honest test result

Bahar scored **2 out of 10 (20%)** on the Week 34 test.

It answered the capital of France and the capital of Japan correctly. It mixed other topics and made spelling mistakes because the first dataset is very small.

This score is my baseline. After each improvement, I will run the test again to check whether Bahar is really getting better.

## What Bahar cannot do yet

- It is not like ChatGPT yet.
- It can make mistakes and mix topics.
- It cannot search the internet.
- The web page only works on my computer through `localhost`.
- It does not have user accounts or subscriptions yet.
- Important information from Bahar should be checked.

## How to run

First create the dataset:

```powershell
python chat_data.py
```

Then train the model:

```powershell
python train_chat.py
```

Talk to Bahar in the terminal:

```powershell
python chat.py
```

Run the honest test:

```powershell
python evaluate_chat.py
```

Run the local web page:

```powershell
python chat_web.py
```

Then open `http://localhost:8002` in a browser.

## Stage 2 plan: bigger and better data

The next stage is to improve Bahar's data before making the model much bigger.

1. Collect and write many more general question-and-answer examples.
2. Cover many topics: everyday help, English, maths, science, geography, computers, business, writing and planning.
3. Use only data I have the right to use. Do not copy ChatGPT answers to clone ChatGPT.
4. Clean the data, remove duplicates and private information, and keep the same User/Assistant format.
5. Keep some test questions separate from training data.
6. Train again and compare the new score with the 2/10 baseline.
7. Later, use a larger model, stronger computers, a real website server, accounts and subscriptions.

## Learning journey

Bahar started as my AI learning project. I learned Python, PyTorch, tokenizers, attention and transformers, then trained small models from scratch.

The venue-listing programs in this repository were practice only. They are not Bahar's final direction. Bahar's final direction is a general AI assistant.

## Author

Built by Ahmad Hussien.
