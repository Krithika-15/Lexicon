# Exercise 2: Using the Ollama Python SDK to interact with a large language model
import ollama
import time

MODEL = "llama3.2"

response = ollama.chat(
    model=MODEL,
    messages=[{"role": "user", "content": "Explain what a large language model is in two sentences."}],
)

print(response.message.content)


# Exercise 3: Tokens count
print(f"Prompt Tokens (Input): {response.prompt_eval_count}")
print(f"Completion Tokens (Output): {response.eval_count}")
text = response.message.content
print(len(text.split()), "words in the response.")

print(response.eval_count/len(text.split()), "tokens per word in the response.")


# Exercise 4: Write the ask() function
def ask(prompt, temperature=0.7, model=MODEL):
    """
    This function takes a prompt and an optional temperature parameter,
    sends it to the LLM, and returns the response.
    """
    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": temperature},
    )
    return response.message.content


print(ask("Say hello in three languages"))
print(ask("Say hello in three languages",1.0))


# Exercise 5: Temperature
print("Temperature 0")
for i in range(3):
    print(ask("Suggest one name for a new bike shop. Answer with the name only.", temperature=0))

print("\nTemperature 1.5")
for i in range(3):
    print(ask("Suggest one name for a new bike shop. Answer with the name only.", temperature=1.5))

# With a temperature of 0, the model will produce more deterministic and focused responses, often repeating similar answers.
# With a higher temperature like 1.5, the model will generate more diverse and creative responses, which may vary significantly between calls.


# Exercise 6: Does the model remember?
print(ask("My name is Krithika."))
print(ask("What is my name?"))

# Models like LLaMA 3 do not have memory between calls. Each call to the model is stateless,
# meaning it does not retain information from previous interactions.
# So when my second call runs messages list contains only the current prompt ie "What is my name?",
# the model does not remember that I introduced myself as Krithika in the first call. It treats each prompt independently.


# Exercise 7: Knowledge cutoff
print(ask("What is the newest version of Python you know about?"))
print(ask("What happened in the news yesterday?"))

# The model names old Python versions and says I'm not able to provide real-time news updates
# and gave suggestions where to find the latest news.
# This is because the model's knowledge is based on data available up to its knowledge cutoff date, which is December 2023 for Llama 3.2.


# Exercise 8: Letters and tokens
print(ask("How many times does the letter r appear in the word strawberry?"))
print("strawberry".count("r"))

# Model gave me twice during the first call and thrice during the second call.
# The correct answer is 3, which is what I got from the second call.
# Python is always correct because it used count() which checks every letter,
# while the model only predicts the answer from tokens.


# Exercise 9:
# During training, the chatbot read a huge amount of text and learnt patterns.
# It works with tokens: a token is a word or part of a word.
# To answer, it predicts the most likely next token, adds it to the text, and then adds more tokens.
# With a low temperature the answers are almost the same every time, and with a high temperature they are more creative.
# It can make mistakes, so always check important information.


# Exercise 10: Compare two models

models  = ["llama3.2", "llama3.2:1b"]
questions = ["What is the newest version of Python you know about? Answer in one sentence.",
             "What happened in the news yesterday? Answer in one sentence.",
             "What is the capital of Sweden? Answer in one sentence.",]

for model in models:
    print(f"\nModel: {model}")
    ask("Hi", model=model)
    for question in questions:
        start = time.perf_counter()
        answer = ask(question, model=model)
        seconds = time.perf_counter() - start
        print(question)
        print(answer)
        print(f"{seconds:.1f} seconds\n")

# Speed: llama3.2 took 7.8 seconds in total and llama3.2:1b took 5.2 seconds, so the 1b model was 1.5 times faster.
# Before I added "Answer in one sentence", the times were 43.5 and 18.9 seconds (about 2.3 times faster).
# It is faster because it has about 1 billion parameters instead of 3 billion, so there is less to calculate for each token.
# Long answers also take more time, because the model writes one token at a time.
# Quality: both said Stockholm, and both said they can't know yesterday's news.
# Both named Python 3.10 as the newest version, but 3.12 was already released in October 2023.
# The 1b model made the bigger mistake: it said 3.10 was released in October 2023, but it was October 2021.
# So llama3.2 was slightly better, and the 1b model was faster.


# Note:
# ask("Hi", model=model)
# The model is a file of about 2 GB, and it takes a few seconds to load into memory.
# Before it can answer, Ollama has to load it into memory, which can take several seconds.
# This happens on the first call.
# After that, the model stays in memory for a while (about 5 minutes by default), so the next calls skip the loading.
