import random

quotes = [
    "Believe in yourself and all that you are.",
    "Push yourself, because no one else will do it for you.",
    "Great things never come from comfort zones.",
    "Dream it. Wish it. Do it.",
    "Success doesn’t just find you. You have to go out and get it."
]

def get_random_quote():
    return random.choice(quotes)

print("✨ Your Random Quote:")
print(get_random_quote())
