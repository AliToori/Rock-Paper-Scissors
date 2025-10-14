# Rock Paper Scissors

This project implements a Rock Paper Scissors game in Python as part of the freeCodeCamp Machine Learning with Python certification. The goal is to create a `player` function in `RPS.py` that competes against four distinct bots (Quincy, Abbey, Kris, and Mrugesh) and achieves at least a 60% win rate against each in 1000-game matches. The strategy adapts to each bot's behavior by analyzing their move patterns and countering them effectively.

---

### Project Overview
The project processes the opponent's previous move and maintains a history to:
1. Use the `player` function in `RPS.py` to return a move ("R", "P", or "S") based on the opponent's last move (`prev_play`) and optional history (`opponent_history`).
2. Implement strategies to counter four bots:
   - **Quincy**: Repeats a fixed sequence ("R", "P", "P", "S", "R").
   - **Abbey**: Counters the player's most frequent moves.
   - **Kris**: Plays the counter to the player's previous move.
   - **Mrugesh**: Counters the player's most frequent move in the last 10 moves.
3. Achieve at least a 60% win rate against each bot by detecting patterns and adapting strategies.
4. Test the `player` function using `main.py` and verify performance with unit tests in `test_module.py`.

---
👨‍💻 **Author**: Ali Toori – Full-Stack Python Developer  
📺 **YouTube**: [@AliToori](https://youtube.com/@AliToori)  
💬 **Telegram**: [@AliToori](https://t.me/@AliToori)  
📂 **GitHub**: [github.com/AliToori](https://github.com/AliToori)

---

### [Replit Project Link](https://replit.com/@AliToori/Sea-Level-Predictor)

---

## 🛠 Tech Stack
* Language: Python 3.10+
* Libraries:
  * Pandas for efficient data manipulation and analysis
  * Matplotlib for creating scatter plots and line visualizations
  * SciPy (scipy.stats) for linear regression calculations
  * Testing: unittest for automated tests

## 📂 Project Structure
```bash
SeaLevelPredictor/
├── SeaLevelPredictor.py       # Core functions for data analysis and visualization
├── main.py                    # Script to run and test the code
├── test_module.py             # Unit tests for freeCodeCamp
├── epa-sea-level.csv          # Dataset containing sea level data
├── requirements.txt           # Python dependencies (Pandas, Matplotlib, SciPy)
└── README.md                  # Project documentation


```
---
## Usage
1. Place epa-sea-level.csv in the same directory as the script.
2. Run the main script:
```bash
python SeaLevelPredictor.py
```
3. Install the required dependencies:
```bash
pip install -r requirements.txt
```
4. Run the main script to generate and display the visualizations:
```bash
python main.py
```
The script will generate three output files:
* sea_level_plot.png: Scatter plot with linear regression lines showing sea level rise predictions.

---
## Contributing
Contributions are welcome! Please:
1. Fork the repository: https://github.com/AliToori/Sea-Level-Predictor.
2. Create a feature branch (git checkout -b feature-name).
3. Commit changes (git commit -m "Add feature").
4. Push to the branch (git push origin feature-name).
5. Open a pull request.

---

## 🙏 Acknowledgments
- Built with Pandas, Matplotlib, and SciPy for data analysis and visualization.
- Part of the [freeCodeCamp Data Analysis with Python](https://www.freecodecamp.org/learn/data-analysis-with-python) certification.
- Data Source: Global Average Absolute Sea Level Change, 1880-2014 from the US Environmental Protection Agency using data from CSIRO, 2015; NOAA, 2015.

## 🆘 Support
For questions, issues, or feedback:

📺 YouTube: [@AliToori](https://youtube.com/@AliToori)  
💬 Telegram: [@AliToori](https://t.me/@AliToori)  
📂 GitHub: [github.com/AliToori](https://github.com/AliToori)