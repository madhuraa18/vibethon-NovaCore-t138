from flask import Flask, render_template

app = Flask(__name__)

TOPICS = [
    {
        "id": 1,
        "title": "Neural Networks",
        "description": "Understand how artificial neurons connect and learn from data.",
        "icon": "🧠",
        "level": "Beginner",
        "duration": "20 min",
        "color": "indigo"
    },
    {
        "id": 2,
        "title": "Prompt Engineering",
        "description": "Master the art of crafting effective prompts for language models.",
        "icon": "✍️",
        "level": "Intermediate",
        "duration": "15 min",
        "color": "violet"
    },
    {
        "id": 3,
        "title": "Transformer Architecture",
        "description": "Explore the attention mechanisms powering modern AI.",
        "icon": "⚡",
        "level": "Advanced",
        "duration": "30 min",
        "color": "blue"
    },
    {
        "id": 4,
        "title": "Reinforcement Learning",
        "description": "Teach agents to make decisions through reward and punishment.",
        "icon": "🎮",
        "level": "Intermediate",
        "duration": "25 min",
        "color": "purple"
    },
    {
        "id": 5,
        "title": "Computer Vision",
        "description": "Enable machines to interpret and understand visual information.",
        "icon": "👁️",
        "level": "Beginner",
        "duration": "18 min",
        "color": "sky"
    },
    {
        "id": 6,
        "title": "Ethics in AI",
        "description": "Navigate the moral landscape of artificial intelligence.",
        "icon": "⚖️",
        "level": "Beginner",
        "duration": "12 min",
        "color": "teal"
    },
]

QUIZ_QUESTIONS = [
    {
        "question": "What does 'LLM' stand for?",
        "options": ["Large Language Model", "Linear Learning Machine", "Layered Logic Module", "Linked Language Map"],
        "answer": 0,
        "explanation": "LLM stands for Large Language Model — AI systems trained on vast text corpora."
    },
    {
        "question": "Which mechanism is central to the Transformer architecture?",
        "options": ["Backpropagation", "Self-Attention", "Gradient Descent", "Max Pooling"],
        "answer": 1,
        "explanation": "Self-Attention allows the model to weigh the importance of different tokens in context."
    },
    {
        "question": "What is 'overfitting' in machine learning?",
        "options": [
            "A model that trains too slowly",
            "A model that generalizes too well",
            "A model that memorizes training data but fails on new data",
            "A model with too few parameters"
        ],
        "answer": 2,
        "explanation": "Overfitting occurs when a model learns noise in the training data, hurting generalization."
    },
    {
        "question": "What does 'temperature' control in language model outputs?",
        "options": ["Processing speed", "Randomness/creativity of responses", "Model size", "Training duration"],
        "answer": 1,
        "explanation": "Temperature scales the probability distribution — higher values produce more varied, creative outputs."
    },
    {
        "question": "Which of these is NOT a type of machine learning?",
        "options": ["Supervised Learning", "Unsupervised Learning", "Reinforcement Learning", "Deterministic Learning"],
        "answer": 3,
        "explanation": "The three main ML paradigms are Supervised, Unsupervised, and Reinforcement Learning."
    }
]

DASHBOARD_STATS = {
    "lessons_completed": 4,
    "total_lessons": len(TOPICS),
    "quiz_score": 80,
    "streak_days": 7,
    "badges": ["Quick Learner", "Quiz Ace", "7-Day Streak"],
    "recent_activity": [
        {"action": "Completed", "item": "Neural Networks", "time": "2h ago"},
        {"action": "Scored 100%", "item": "Quiz: Basics of AI", "time": "Yesterday"},
        {"action": "Started", "item": "Transformer Architecture", "time": "2 days ago"},
        {"action": "Earned badge", "item": "7-Day Streak 🔥", "time": "Today"},
    ]
}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/learn")
def learn():
    return render_template("learn.html", topics=TOPICS)


@app.route("/quiz")
def quiz():
    return render_template("quiz.html", questions=QUIZ_QUESTIONS)


@app.route("/dashboard")
def dashboard():
    progress = int((DASHBOARD_STATS["lessons_completed"] / DASHBOARD_STATS["total_lessons"]) * 100)
    return render_template("dashboard.html", stats=DASHBOARD_STATS, progress=progress)


if __name__ == "__main__":
    app.run(debug=True)
