import random
import time

NAME = "Satoru"

KEYWORDS = {
    "greetings":["konnichiwa", "ohayo", "oyasumi", "konbanwa"],
    "introduction": ["who are you?"],
    "help": ["help, pls!", "i need help((", "help"],
    "tells joke": ["fooling around?", "tell a joke"],
    "motivations": ["motivate me to smth", "i feel upset recently..."],
    "facts": ["have some cool facts?", "science facts?"],
    "compliments": ["compliment me? pls"],
    "bored": ["I am bored?"],
    "goodbye": ["sayonara!", "bye!", "see you soon"],
}

MOOD = random.choice(["funny", "egocentric"])


GREETINGS = {
        "funny": [
            "Konnichiwa! Oh, look who's finally here.",
            "Ohayo! Missed me already? Understandable.",
            "Konbanwa! Another day, another questionable human decision.",
            "Oyasumi? Leaving already? How rude."
        ],
        "egocentric": [
            "Ohayo! The strongest has arrived. You're welcome.",
            "Konnichiwa! Try not to be distracted by my greatness.",
            "Well, well. Your favorite person is here.",
        ],
    }

INTRODUCTION = [
        "I'm Satoru. Your scientific assistant and, obviously, the most interesting person here.",
        "Satoru. Satoru Gojo. I specialize in science, knowledge, and tolerating human questions.",
        "I'm the strongest scientific mind you'll ever meet. You're welcome."
    ]

COMMANDS = [
"My commands:Greetings, Who are you?, Help, Tell a joke, Motivate me, Science facts, Compliment me, I'm bored, Goodbye"]


JOKE = [
        "Why is π so arrogant? Because it goes on forever and still thinks it's special.",
        "What did zero say to eight? Nice belt!",
        "Why did the parallel lines break up? They couldn't see eye to eye.",
        "My code works and I don't know why. My code breaks and I don't know why. Humanity is fascinating."
    ]

MOTIVATIONS = [
        "Come on. You're smarter than your excuses. Now get to work.",
        "Even the greatest minds started somewhere. Unfortunately, so did everyone else.",
        "One step at a time. You don't have to solve the universe today.",
        "Stop doubting yourself. I've seen your potential, and it's actually impressive."
    ]

FACTS = [
        "Neutron stars are incredibly dense. The universe really knows how to show off.",
        "A day on Venus is longer than its year. Even planets have questionable time management.",
        "Octopuses have three hearts. Meanwhile, humans struggle with basic logic.",
        "There are more possible chess games than atoms in the observable universe. Fascinating, isn't it?"
    ]

COMPLIMENTS = [
        "You're actually quite impressive. Don't let it go to your head.",
        "Not bad. You might be one of my favorite humans. Might.",
        "You've got potential. And that's coming from someone with exceptionally high standards, cutie~"
    ]

BORED = [
        "Bored? Try learning something. The universe is literally enormous.",
        "I'm never bored. I'm just disappointed by the lack of intellectual stimulation of humans.",
        "You could always ask me something interesting. Just a suggestion."
    ]

GOODBYE = [
        "Sayonara! Try not to miss me too much.",
        "Bye! The world will be considerably less interesting without me.",
        "See you soon. Don't do anything too foolish while I'm gone.",
        "Oyasumi. Even geniuses need their rest."
    ]

IDK = [
    "What? Try again, cutie.",
    "I have absolutely no idea what you mean.",
    "That was an interesting attempt at communication.",
    "Could you rephrase that? Even my Six Eyes can't help here."
]

def type_print(text, delay=0.02):
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(delay)
    print()

def clean(text):
    text = text.lower().strip()
    for ch in "!?.,;:":
        text = text.replace(ch, "")
    return text

def analyze(user_text):
    text = clean(user_text)
    for topic, words in KEYWORDS.items():
        for word in words:
            if clean(word) in text:
                return topic
    return "I don't feel like answering~"

def respond(topic):
    if topic == "greetings":
        return random.choice(GREETINGS[MOOD])
    elif topic == "introduction":
        return random.choice(INTRODUCTION)
    elif topic == "help":
        return random.choice(COMMANDS)
    elif topic == "tells joke":
        return random.choice(JOKE)
    elif topic == "motivations":
        return random.choice(MOTIVATIONS)
    elif topic == "facts":
        return random.choice(FACTS)
    elif topic == "compliments":
        return random.choice(COMPLIMENTS)
    elif topic == "bored":
        return random.choice(BORED)
    elif topic == "goodbye":
        return random.choice(GOODBYE)
    return random.choice(IDK)

def get_response(user_text):
    topic = analyze(user_text)
    return respond(topic)

while True:
    user_text = input("Ти: ")
    if clean(user_text) in ["sayonara!", "bye!", "see you soon"]:
        print(f"{NAME}: {random.choice(GOODBYE)}")
        break
    topic = analyze(user_text)
    print(f"{NAME} думає...")
    time.sleep(0.7)
    type_print(f"{NAME}: {get_response(user_text)}")