
import random

QUESTION_BANK = {

    "python": [
        {
            "question": "Which keyword is used to define a function in Python?",
            "options": {
                "A": "function",
                "B": "def",
                "C": "fun",
                "D": "define"
            },
            "answer": "B",
            "explanation": "The def keyword is used to define a function."
        },
        {
            "question": "Which data type stores True or False?",
            "options": {
                "A": "int",
                "B": "str",
                "C": "bool",
                "D": "float"
            },
            "answer": "C",
            "explanation": "Boolean values are True and False."
        },
        {
            "question": "Which symbol is used for comments in Python?",
            "options": {
                "A": "#",
                "B": "//",
                "C": "/*",
                "D": "&"
            },
            "answer": "A",
            "explanation": "Python uses # for single-line comments."
        },
        {
            "question": "Which function displays output in Python?",
            "options": {
                "A": "input()",
                "B": "print()",
                "C": "show()",
                "D": "display()"
            },
            "answer": "B",
            "explanation": "print() displays output."
        },
        {
            "question": "Which collection stores key-value pairs?",
            "options": {
                "A": "List",
                "B": "Tuple",
                "C": "Set",
                "D": "Dictionary"
            },
            "answer": "D",
            "explanation": "A dictionary stores data as key-value pairs."
        }
    ],

    "html": [
        {
            "question": "What does HTML stand for?",
            "options": {
                "A": "Hyper Text Markup Language",
                "B": "High Text Machine Language",
                "C": "Hyperlinks Text Mark Language",
                "D": "Home Tool Markup Language"
            },
            "answer": "A",
            "explanation": "HTML stands for Hyper Text Markup Language."
        },
        {
            "question": "Which tag creates a paragraph?",
            "options": {
                "A": "<h1>",
                "B": "<p>",
                "C": "<div>",
                "D": "<br>"
            },
            "answer": "B",
            "explanation": "The p tag creates a paragraph."
        },
        {
            "question": "Which tag inserts an image?",
            "options": {
                "A": "<image>",
                "B": "<picture>",
                "C": "<img>",
                "D": "<src>"
            },
            "answer": "C",
            "explanation": "The img tag inserts an image."
        },
        {
            "question": "Which tag creates a hyperlink?",
            "options": {
                "A": "<a>",
                "B": "<link>",
                "C": "<href>",
                "D": "<url>"
            },
            "answer": "A",
            "explanation": "The a tag creates a hyperlink."
        },
        {
            "question": "Which tag creates the largest heading?",
            "options": {
                "A": "<h6>",
                "B": "<head>",
                "C": "<heading>",
                "D": "<h1>"
            },
            "answer": "D",
            "explanation": "h1 represents the largest heading."
        }
    ],

    "ai": [
        {
            "question": "What does AI stand for?",
            "options": {
                "A": "Automatic Internet",
                "B": "Artificial Intelligence",
                "C": "Advanced Information",
                "D": "Automated Interface"
            },
            "answer": "B",
            "explanation": "AI stands for Artificial Intelligence."
        },
        {
            "question": "Which is an example of machine learning?",
            "options": {
                "A": "A paper notebook",
                "B": "A basic switch",
                "C": "Email spam detection",
                "D": "A wooden table"
            },
            "answer": "C",
            "explanation": "Spam detection can use machine learning."
        },
        {
            "question": "What is a dataset?",
            "options": {
                "A": "A collection of data",
                "B": "A programming language",
                "C": "A computer screen",
                "D": "A keyboard"
            },
            "answer": "A",
            "explanation": "A dataset is an organized collection of data."
        },
        {
            "question": "Which field helps computers understand human language?",
            "options": {
                "A": "Networking",
                "B": "Graphics",
                "C": "Storage",
                "D": "Natural Language Processing"
            },
            "answer": "D",
            "explanation": "Natural Language Processing helps computers work with human language."
        },
        {
            "question": "What is the main purpose of training an AI model?",
            "options": {
                "A": "To decorate a computer",
                "B": "To learn patterns from data",
                "C": "To increase screen size",
                "D": "To print documents"
            },
            "answer": "B",
            "explanation": "Training helps a model learn patterns from examples."
        }
    ]
}



def generate_quiz(topic, difficulty, count):

    # Convert topic into lowercase
    key = topic.lower().strip()

    # Identify the topic
    if "python" in key:
        key = "python"

    elif "html" in key:
        key = "html"

    elif "artificial intelligence" in key or key == "ai":
        key = "ai"

    # Check whether topic exists
    if key not in QUESTION_BANK:
        raise ValueError(
            "Currently supported topics are Python, HTML and AI."
        )


    if count not in [5, 10, 15]:
        raise ValueError("Choose 5, 10 or 15 questions.")

    
    questions = random.sample(
        QUESTION_BANK[key],
        min(count, len(QUESTION_BANK[key]))
    )

    # Return quiz details
    return {
        "topic": topic,
        "difficulty": difficulty,
        "mode": "Demo Question Bank",
        "questions": questions
    }

