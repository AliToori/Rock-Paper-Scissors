# Rock Paper Scissors

This project implements a Rock Paper Scissors game in Python as part of the freeCodeCamp Machine Learning with Python certification. The goal is to create a `player` function in `RPS.py` that competes against four distinct bots (Quincy, Abbey, Kris, and Mrugesh) and achieves at least a 60% win rate against each in 1000-game matches. The strategy adapts to each bot's behavior by analyzing their move patterns and countering them effectively.

---

### Project Overview
The project processes data from epa-sea-level.csv to:
1. Use Pandas to import the data.
2. Create a scatter plot using the Year column as the x-axis and the CSIRO Adjusted Sea Level column as the y-axis.
3. Use the linregress function from scipy.stats to get the slope and y-intercept of the line of best fit over the entire dataset. Plot the line extending through the year 2050 to predict sea level rise.
4. Plot a second line of best fit using only data from the year 2000 through the most recent year, also extending through 2050 to predict sea level rise if recent trends continue.
5. Add labels: x-axis as "Year", y-axis as "Sea Level (inches)", and title as "Rise in Sea Level".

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