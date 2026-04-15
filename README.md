# Interactive AIML Learning Platform

An interactive web-based platform for learning Artificial Intelligence and Machine Learning concepts through structured modules, quizzes, coding playground, and real-world ML demos.

## Features

- **User Authentication**: Secure registration and login system
- **Structured Learning Modules**: Organized AIML content by difficulty level
- **Interactive Coding Playground**: In-browser Python code execution
- **Decision Tree Game**: Educational mini-game for ML concepts
- **Quiz System**: Multiple-choice questions with instant feedback
- **Spam Detection Demo**: Real ML model demonstration
- **User Dashboard**: Progress tracking and statistics
- **Leaderboard**: Competitive ranking system

## Tech Stack

- **Backend**: Python Flask
- **Frontend**: HTML, CSS (TailwindCSS), JavaScript
- **Database**: SQLite with SQLAlchemy
- **Authentication**: Flask-Login
- **ML Libraries**: scikit-learn, pandas, numpy

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python app.py
   ```
4. Open your browser to `http://localhost:5000`

## Project Structure

```
aiml-platform/
├── app.py                 # Main Flask application
├── models.py             # Database models
├── requirements.txt      # Python dependencies
├── README.md            # Project documentation
├── templates/           # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── modules.html
│   ├── module_detail.html
│   ├── quiz.html
│   ├── quiz_result.html
│   ├── playground.html
│   ├── game.html
│   ├── leaderboard.html
│   └── spam_demo.html
└── static/              # Static assets
    ├── css/
    └── js/
```

## Usage

1. Register a new account or login
2. Browse learning modules by difficulty
3. Complete modules and take quizzes
4. Practice coding in the playground
5. Play the decision tree game
6. Try the spam detection demo
7. Check your progress on the dashboard
8. Compete on the leaderboard

## License

This project is built for educational purposes.
