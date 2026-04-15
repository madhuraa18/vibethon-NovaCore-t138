import os
import json
import subprocess
import sys
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash
from models import db, User, Module, QuizQuestion, QuizResult, GameResult
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
import pickle
import tempfile

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///aiml_platform.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Initialize database and create sample data
def init_db():
    with app.app_context():
        db.create_all()

        # Create sample modules if not exist
        if Module.query.count() == 0:
            modules_data = [
                {
                    'title': 'What is AI',
                    'description': 'Introduction to Artificial Intelligence',
                    'level': 'Beginner',
                    'content': '''
                    <h2>What is Artificial Intelligence?</h2>
                    <p>AI is the simulation of human intelligence in machines that are programmed to think and learn like humans.</p>
                    <h3>Example:</h3>
                    <p>Voice assistants like Siri or Alexa use AI to understand and respond to your questions.</p>
                    <h3>Python Code:</h3>
                    <pre><code>print("Hello, AI World!")</code></pre>
                    ''',
                    'order': 1
                },
                {
                    'title': 'What is Machine Learning',
                    'description': 'Understanding ML fundamentals',
                    'level': 'Beginner',
                    'content': '''
                    <h2>Machine Learning</h2>
                    <p>ML is a subset of AI that enables computers to learn without being explicitly programmed.</p>
                    <h3>Supervised vs Unsupervised:</h3>
                    <ul>
                        <li>Supervised: Learning with labeled data</li>
                        <li>Unsupervised: Learning with unlabeled data</li>
                    </ul>
                    ''',
                    'order': 2
                },
                {
                    'title': 'Decision Trees',
                    'description': 'Tree-based classification algorithms',
                    'level': 'Intermediate',
                    'content': '''
                    <h2>Decision Trees</h2>
                    <p>Decision trees are flowchart-like structures that make decisions based on features.</p>
                    <h3>Example:</h3>
                    <p>Should I play tennis? Based on weather conditions.</p>
                    ''',
                    'order': 3
                }
            ]
            for mod in modules_data:
                module = Module(**mod)
                db.session.add(module)
            db.session.commit()

        # Create sample quiz questions
        if QuizQuestion.query.count() == 0:
            quiz_data = [
                {
                    'question': 'What type of learning uses labeled data?',
                    'options': json.dumps(['Reinforcement', 'Supervised', 'Unsupervised', 'Clustering']),
                    'correct_answer': 1,
                    'explanation': 'Supervised learning uses labeled training data.'
                },
                {
                    'question': 'What is overfitting?',
                    'options': json.dumps(['Model too simple', 'Model memorizes training data', 'Model too slow', 'Model too fast']),
                    'correct_answer': 1,
                    'explanation': 'Overfitting occurs when a model performs well on training data but poorly on new data.'
                }
            ]
            for q in quiz_data:
                quiz = QuizQuestion(**q)
                db.session.add(quiz)
            db.session.commit()

# Train spam model
def train_spam_model():
    # Simple dataset
    data = {
        'text': [
            'Win a free iPhone now!',
            'Meeting at 3 PM tomorrow',
            'Congratulations! You won lottery',
            'Project deadline extended',
            'Buy cheap viagra online',
            'Team lunch on Friday',
            'URGENT: Your account is suspended',
            'Happy birthday!',
            'Get rich quick scheme',
            'Code review requested'
        ],
        'label': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0]  # 1=spam, 0=ham
    }
    df = pd.DataFrame(data)

    vectorizer = CountVectorizer()
    X = vectorizer.fit_transform(df['text'])
    y = df['label']

    model = MultinomialNB()
    model.fit(X, y)

    return model, vectorizer

spam_model, spam_vectorizer = train_spam_model()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/learn')
def learn():
    # Sample topics data - in a real app, this would come from database
    topics = [
        {
            'id': 1,
            'title': 'What is AI',
            'description': 'Introduction to Artificial Intelligence fundamentals',
            'level': 'Beginner',
            'icon': '🤖',
            'duration': '5 min read'
        },
        {
            'id': 2,
            'title': 'Machine Learning Basics',
            'description': 'Understanding ML concepts and algorithms',
            'level': 'Beginner',
            'icon': '🧠',
            'duration': '8 min read'
        },
        {
            'id': 3,
            'title': 'Decision Trees',
            'description': 'Tree-based classification algorithms',
            'level': 'Intermediate',
            'icon': '🌳',
            'duration': '12 min read'
        },
        {
            'id': 4,
            'title': 'Neural Networks',
            'description': 'Deep learning and neural network fundamentals',
            'level': 'Advanced',
            'icon': '🕸️',
            'duration': '15 min read'
        }
    ]
    return render_template('learn.html', topics=topics)

@app.route('/topic/<int:topic_id>')
def topic_detail(topic_id):
    # Sample topic data - in a real app, this would come from database
    topics = {
        1: {
            'id': 1,
            'title': 'What is AI',
            'description': 'Introduction to Artificial Intelligence fundamentals',
            'level': 'Beginner',
            'icon': '🤖',
            'duration': '5 min read',
            'content': '''
            <h2>What is Artificial Intelligence?</h2>
            <p>AI is the simulation of human intelligence in machines that are programmed to think and learn like humans.</p>
            <h3>Key Concepts:</h3>
            <ul>
                <li><strong>Machine Learning:</strong> Algorithms that learn from data</li>
                <li><strong>Deep Learning:</strong> Neural networks with multiple layers</li>
                <li><strong>Natural Language Processing:</strong> Understanding human language</li>
            </ul>
            <h3>Real-world Applications:</h3>
            <p>AI powers voice assistants, recommendation systems, autonomous vehicles, and medical diagnosis tools.</p>
            '''
        },
        2: {
            'id': 2,
            'title': 'Machine Learning Basics',
            'description': 'Understanding ML concepts and algorithms',
            'level': 'Beginner',
            'icon': '🧠',
            'duration': '8 min read',
            'content': '''
            <h2>Machine Learning Fundamentals</h2>
            <p>ML is a subset of AI that enables computers to learn without being explicitly programmed.</p>
            <h3>Types of Machine Learning:</h3>
            <ul>
                <li><strong>Supervised Learning:</strong> Learning with labeled data</li>
                <li><strong>Unsupervised Learning:</strong> Finding patterns in unlabeled data</li>
                <li><strong>Reinforcement Learning:</strong> Learning through trial and error</li>
            </ul>
            <h3>Common Algorithms:</h3>
            <p>Linear Regression, Decision Trees, Neural Networks, Support Vector Machines</p>
            '''
        }
    }

    topic = topics.get(topic_id)
    if not topic:
        return redirect(url_for('learn'))

    return render_template('detail.html', topic=topic)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        if User.query.filter_by(username=username).first():
            flash('Username already exists')
            return redirect(url_for('register'))

        if User.query.filter_by(email=email).first():
            flash('Email already exists')
            return redirect(url_for('register'))

        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        flash('Registration successful!')
        return redirect(url_for('login'))

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('dashboard'))

        flash('Invalid credentials')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    modules = Module.query.all()
    user_progress = json.loads(current_user.progress or '{}')
    completed = len([m for m in modules if str(m.id) in user_progress])
    progress = int((completed / len(modules)) * 100) if modules else 0

    quiz_results = QuizResult.query.filter_by(user_id=current_user.id).all()
    avg_quiz_score = sum([r.score for r in quiz_results]) / len(quiz_results) if quiz_results else 0

    game_results = GameResult.query.filter_by(user_id=current_user.id).all()
    best_game_score = max([r.score for r in game_results]) if game_results else 0

    return render_template('dashboard.html',
                         progress=progress,
                         avg_quiz_score=avg_quiz_score,
                         best_game_score=best_game_score,
                         modules=modules,
                         user_progress=user_progress,
                         current_user=current_user)

@app.route('/modules')
@login_required
def modules():
    modules = Module.query.order_by(Module.order).all()
    return render_template('modules.html', modules=modules)

@app.route('/module/<int:module_id>')
@login_required
def module_detail(module_id):
    module = Module.query.get_or_404(module_id)
    progress = json.loads(current_user.progress or '{}')
    completed = str(module_id) in progress

    # Mark as completed
    if not completed:
        progress[str(module_id)] = True
        current_user.progress = json.dumps(progress)
        db.session.commit()

    return render_template('module_detail.html', module=module)

@app.route('/quiz')
def quiz_demo():
    return render_template('quiz_demo.html')

@app.route('/submit_quiz/<int:module_id>', methods=['POST'])
@login_required
def submit_quiz(module_id):
    questions = QuizQuestion.query.filter_by(module_id=module_id).all()
    score = 0
    total = len(questions)

    for question in questions:
        user_answer = int(request.form.get(f'question_{question.id}', -1))
        if user_answer == question.correct_answer:
            score += 1

    # Save result
    result = QuizResult(user_id=current_user.id, quiz_id=module_id, score=int((score/total)*100))
    db.session.add(result)
    current_user.score += score
    db.session.commit()

    return render_template('quiz_result.html', score=score, total=total)

@app.route('/playground')
@login_required
def playground():
    return render_template('playground.html')

@app.route('/run_code', methods=['POST'])
@login_required
def run_code():
    code = request.json.get('code', '')
    if not code.strip():
        return jsonify({'output': '', 'error': 'No code provided'})

    try:
        # Create a temporary file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write(code)
            temp_file = f.name

        # Run the code
        result = subprocess.run([sys.executable, temp_file], capture_output=True, text=True, timeout=10)
        output = result.stdout + result.stderr

        # Clean up
        os.unlink(temp_file)

        return jsonify({'output': output, 'error': None})
    except subprocess.TimeoutExpired:
        return jsonify({'output': '', 'error': 'Code execution timed out'})
    except Exception as e:
        return jsonify({'output': '', 'error': str(e)})

@app.route('/game')
@login_required
def game():
    return render_template('game.html')

@app.route('/submit_game_score', methods=['POST'])
@login_required
def submit_game_score():
    score = int(request.json.get('score', 0))
    result = GameResult(user_id=current_user.id, score=score)
    db.session.add(result)
    db.session.commit()
    return jsonify({'success': True})

@app.route('/spam_demo')
@login_required
def spam_demo():
    return render_template('spam_demo.html')

@app.route('/predict_spam', methods=['POST'])
@login_required
def predict_spam():
    text = request.json.get('text', '')
    if not text:
        return jsonify({'prediction': 'Please enter some text'})

    X = spam_vectorizer.transform([text])
    prediction = spam_model.predict(X)[0]
    result = 'Spam' if prediction == 1 else 'Not Spam'
    return jsonify({'prediction': result})

@app.route('/leaderboard')
@login_required
def leaderboard():
    # Simple leaderboard based on total score
    users = User.query.order_by(User.score.desc()).limit(10).all()
    return render_template('leaderboard.html', users=users or [])

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(e):
    return render_template('500.html'), 500

if __name__ == '__main__':
    with app.app_context():
        init_db()
    app.run(debug=True)