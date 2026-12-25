# Bahar Stage 3 plan: broader data and bigger model

Goal: Ahmad's own general AI assistant, similar to ChatGPT, trained from scratch, later on a real website with accounts and subscriptions. Not a venue-only AI and not connected to an existing AI model.

## What Lesson 57 proved

- Bahar v14 final: honest 10/10, 5/5; fixed/seen 6/10, 3/5; fresh unseen 0/10, 0/5.
- Bahar v16 final: honest 8/10, 4/5; fixed/seen 5/10, 4/5; fresh unseen 0/10, 0/5.
- The small character model mostly memorises small data. Adding only test questions would cheat the unseen test and would not make a general assistant.

## Stage 3 steps

1. **Protect the unseen test**
   - Keep Lesson 57 unseen questions out of training.
   - Make new unseen sets later and check exact overlap before calling them unseen.
   - Score with accepted phrases, not one expected word.

2. **Build much broader data**
   - Grow from about 535 examples to about 2,000, then 5,000 examples in stages.
   - Many topics: everyday life, school, science, geography, history, English, maths, coding, health safety, money basics, work, travel and conversation.
   - Varied wording, capital and lowercase, short and longer answers.
   - Balanced topics, shuffled, duplicates removed, counts printed.
   - Only data Ahmad has the right to use. Do not copy ChatGPT answers or private data.

3. **Improve tokenisation**
   - Character model is weak for new words.
   - Learn word/subword tokens in a small lesson before scaling the model.

4. **Bigger model in stages**
   - Increase embedding size, layers and context slowly.
   - Check training time on Ahmad's computer before each increase.
   - No paid GPU, hosting, domain or dataset without a price and Ahmad's approval.

5. **Train and test fairly**
   - Save best and final checkpoints.
   - Test honest, fixed/seen and fresh unseen with phrase scoring.
   - Keep the best model overall, not only the newest.
   - Update chat/web only when a model really beats v14 overall.

6. **Later product stages**
   - Real website server, accounts, safety, privacy, payments and subscriptions only after the model is much stronger and useful.

## Next lesson

Build dataset v16 as the first broader-data step: add many general topics without using Lesson 57 unseen questions, keep maths balanced, shuffle, print counts, then train and test fairly.
