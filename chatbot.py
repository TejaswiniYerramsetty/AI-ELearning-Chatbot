import nltk
import random

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download tokenizer once
nltk.download('punkt')

# =====================================================
# KNOWLEDGE BASE
# =====================================================

questions = [
    "what is python",
    "what is ai",
    "what is machine learning",
    "what is flask",
    "difference between list and tuple",
    "what is loop",
    "what is function",
    "what is dbms",
    "what is operating system",
    "what is oops",
    "what is inheritance",
    "what is polymorphism",
    "what is encapsulation",
    "what is abstraction",
    "what is linked list",
    "what is stack",
    "what is queue",
    "what is binary tree",
    "what is data structure",
    "what is computer network",
    "what is software engineering"
]

answers = [
    "Python is a high-level programming language used for AI, web development and data science.",
    "Artificial Intelligence enables machines to mimic human intelligence.",
    "Machine Learning is a subset of AI that learns patterns from data.",
    "Flask is a lightweight Python web framework.",
    "Lists are mutable while tuples are immutable.",
    "Loops execute a block of code repeatedly.",
    "Functions are reusable blocks of code.",
    "DBMS is software used to manage databases.",
    "Operating System manages hardware and software resources.",
    "OOPS stands for Object-Oriented Programming System.",
    "Inheritance allows a child class to acquire properties of a parent class.",
    "Polymorphism allows one interface to perform different actions.",
    "Encapsulation binds data and methods together.",
    "Abstraction hides implementation details.",
    "Linked List is a linear data structure consisting of nodes.",
    "Stack follows LIFO principle.",
    "Queue follows FIFO principle.",
    "Binary Tree is a hierarchical structure with at most two children.",
    "Data Structure organizes data efficiently.",
    "Computer Network connects devices for communication.",
    "Software Engineering is the systematic development of software."
]

# =====================================================
# GREETINGS
# =====================================================

greetings = ["hello", "hi", "hey", "good morning", "good evening"]

greeting_responses = [
    "Hello 👋",
    "Hi Student!",
    "Welcome to AI Learning Assistant!",
    "Greetings! How can I help you?"
]

# =====================================================
# HR INTERVIEW QUESTIONS
# =====================================================

hr_interview = {
    "tell me about yourself":
        "I am a motivated student with strong problem-solving and communication skills.",

    "what are your strengths":
        "My strengths are quick learning, teamwork and adaptability.",

    "what are your weaknesses":
        "I sometimes focus too much on details but continuously improve efficiency.",

    "why should we hire you":
        "I am dedicated, adaptable and eager to contribute effectively.",

    "where do you see yourself in 5 years":
        "I see myself growing professionally and contributing to impactful projects."
}

# =====================================================
# TECHNICAL INTERVIEW QUESTIONS
# =====================================================

technical_interviews = {

    "python": """
🐍 Python Interview Questions

1. What is Python?
2. What are Python data types?
3. Difference between list and tuple?
4. What is OOP?
5. What is inheritance?
6. What is polymorphism?
7. What is encapsulation?
8. What is abstraction?
9. What are modules?
10. What are decorators?
""",

    "dbms": """
🗄 DBMS Interview Questions

1. What is DBMS?
2. What is Normalization?
3. What is Primary Key?
4. What is Foreign Key?
5. What are Joins?
6. What is SQL?
7. What is ACID Property?
"""
}

# =====================================================
# CODING EXAMPLES
# =====================================================

coding_examples = {

    "python hello world":
"""
print("Hello World")
""",

    "python for loop":
"""
for i in range(5):
    print(i)
""",

    "python factorial":
"""
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)

print(factorial(5))
""",

    "python fibonacci":
"""
a, b = 0, 1

for i in range(10):
    print(a)
    a, b = b, a + b
"""
}

# =====================================================
# SUBJECT NOTES
# =====================================================

subjects = {

    "dbms":
        "DBMS manages data efficiently using tables, queries and transactions.",

    "operating system":
        "Operating System acts as an interface between hardware and users.",

    "computer networks":
        "Computer Networks enable communication among connected devices.",

    "software engineering":
        "Software Engineering applies engineering principles to software development."
}

# =====================================================
# QUIZ
# =====================================================

quiz_questions = [

    {
        "question":
            "What is Python?\n\nA) Programming Language\nB) Browser\nC) Database",
        "answer": "a"
    },

    {
        "question":
            "DBMS stands for?\n\nA) Database Management System\nB) Data Binary Machine System\nC) Database Main Software",
        "answer": "a"
    },

    {
        "question":
            "AI stands for?\n\nA) Operating System\nB) Artificial Intelligence\nC) Computer Network",
        "answer": "b"
    }
]

current_quiz_answer = None

# =====================================================
# CHATBOT RESPONSE FUNCTION
# =====================================================

def get_response(user_input):

    global current_quiz_answer

    user_input = user_input.lower().strip()

    # Greetings
    if user_input in greetings:
        return random.choice(greeting_responses)

    # HR Interview
    if user_input in hr_interview:
        return hr_interview[user_input]

    # Technical Interview
    if "interview" in user_input:

        if "python" in user_input:
            return technical_interviews["python"]

        elif "dbms" in user_input:
            return technical_interviews["dbms"]

        else:
            return """
Available Interview Topics:

• Python
• DBMS

Examples:
python interview questions
dbms interview questions
"""

    # Coding Examples
    if user_input in coding_examples:
        return coding_examples[user_input]

    # Subject Notes
    if user_input in subjects:
        return subjects[user_input]

    # Quiz
    if "quiz" in user_input:

        quiz = random.choice(quiz_questions)

        current_quiz_answer = quiz["answer"]

        return quiz["question"]

    if user_input in ["a", "b", "c"]:

        if current_quiz_answer is None:
            return "Start a quiz first by typing 'quiz'."

        if user_input == current_quiz_answer:
            return "✅ Correct Answer!"
        else:
            return f"❌ Wrong Answer. Correct answer is {current_quiz_answer.upper()}"

    # TF-IDF Matching
    all_questions = questions + [user_input]

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(all_questions)

    similarity = cosine_similarity(vectors[-1], vectors[:-1])

    best_match_index = similarity.argmax()

    best_score = similarity[0][best_match_index]

    if best_score > 0.3:
        return answers[best_match_index]

    return """
I couldn't understand your question.

I can help with:

• Python
• AI
• Machine Learning
• Flask
• OOPS
• DBMS
• Operating System
• Computer Networks
• Software Engineering
• Interview Questions
• Coding Examples
• Quiz

Examples:
What is Python?
Python Interview Questions
Python Factorial
Quiz
"""
