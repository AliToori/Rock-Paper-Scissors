# sea_level_predictor.py
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', label='Data')

    # Create first line of best fit (using all data)
    slope, intercept, _, _, _ = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_extended = range(df['Year'].min(), 2051)  # Extend to 2050
    line1 = [slope * year + intercept for year in years_extended]
    plt.plot(years_extended, line1, color='red', label='Fit (1880 onwards)')

    # Create second line of best fit (using data from 2000 onwards)
    recent_data = df[df['Year'] >= 2000]
    slope_recent, intercept_recent, _, _, _ = linregress(recent_data['Year'], recent_data['CSIRO Adjusted Sea Level'])
    years_recent = range(2000, 2051)  # Extend to 2050
    line2 = [slope_recent * year + intercept_recent for year in years_recent]
    plt.plot(years_recent, line2, color='green', label='Fit (2000 onwards)')

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()

    # Save plot and return figure
    plt.savefig('sea_level_plot.png')
    plt.close()

# Call the function to generate the plot
draw_plot()