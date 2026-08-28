# 🎰 Guessing Game - Number Guessing Casino

An interactive **Desktop Game** built with **Python** where you guess a randomly generated number. This project demonstrates GUI programming, game logic, database management, and score tracking. Perfect for learning intermediate Python concepts!

---

## 📋 About This Project

Guessing Game is a Python desktop application that demonstrates:
- **GUI Programming** - Creating interactive games with Tkinter
- **Game Logic** - Implementing game mechanics and difficulty levels
- **Database Management** - Storing and retrieving player scores with SQLite
- **Object-Oriented Programming** - Using classes for Game and Database
- **Progressive Hints** - Helping players with strategic feedback

A fun casino-style number guessing game with multiple difficulty levels and a leaderboard!

---

## ✨ Key Features

### 🎮 **Three Difficulty Modes**
- **EASY** - Guess a number between 0-50
- **MEDIUM** - Guess a number between 0-100
- **HARD** - Guess a number between 0-1000

### 🎯 **Smart Hint System**
- Real-time feedback: "The number is bigger/smaller"
- Random hint colors for visual variety
- Special hint at 10 tries: "The number is even/odd"
- Game ends after 20 incorrect guesses

### 🏆 **Score Tracking**
- Top 10 leaderboard displayed in real-time
- Scores saved to SQLite database
- Player nicknames and scores tracked

### 💾 **Persistent Data**
- SQLite database stores all game results
- Leaderboard persists between sessions

### 🎨 **User-Friendly Interface**
- Clean, organized layout
- Radio buttons for difficulty selection
- Input validation and error messages

---

## 🛠️ Technologies Used

| Technology | Purpose |
|-----------|---------|
| **Python 3** | Core programming language |
| **Tkinter** | GUI framework |
| **SQLite3** | Database for score storage |
| **Random Module** | Number generation |

---

## 📂 Project Structure

```
Guessing_Game/
├── main.py              # Main application and GUI
├── guessing.py          # Game logic class
├── database.py          # Database management class
├── rd_button.py         # Custom radio button widget
├── scores.db            # SQLite database (auto-created)
└── README.md            # This file
```

---

## 🚀 How to Use

### Installation

1. **Install Python 3** (if not already installed)
   - Download from [python.org](https://www.python.org/)

2. **Clone the Repository**
   ```bash
   git clone https://github.com/SpeedVlad/Guessing_Game.git
   cd Guessing_Game
   ```

### Running the Game

```bash
python main.py
```

---

## 📖 How to Play

1. **Choose Difficulty Level** - Select Easy, Medium, or Hard
2. **Enter Your Nickname** - Type your player name
3. **Click "Start"** - Game begins with a random number
4. **Make Your Guesses** - Enter numbers and click "Guess!"
5. **Read the Hints** - Follow feedback to narrow down the number
6. **Win or Lose** - Guess correctly or reach 20 tries
7. **Check Leaderboard** - See your rank on the Top 10 list

---

## 💡 Learning Outcomes

This project demonstrates:

✅ **Object-Oriented Programming**
- Game class for game logic
- DB class for database operations
- Encapsulation and methods

✅ **Database Management**
- Creating tables with SQL
- Inserting and querying records
- Sorting results

✅ **GUI Programming**
- Tkinter widgets and layout
- Event handling
- Dynamic updates

✅ **Game Design**
- Difficulty scaling
- Progressive hints
- Score calculation

---

**Created by:** SpeedVlad  
**Type:** Desktop Game / Learning Project  
**Difficulty:** Intermediate  
**Technologies:** Python, Tkinter, SQLite3
