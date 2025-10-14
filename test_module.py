import unittest
import pandas as pd
import matplotlib.pyplot as plt
from sea_level_predictor import draw_plot
import os


class SeaLevelPredictorTestCase(unittest.TestCase):
    def setUp(self):
        self.data = pd.read_csv('epa-sea-level.csv')
        self.fig = draw_plot()

    def test_plot_exists(self):
        self.assertTrue(os.path.exists('sea_level_plot.png'), "The plot file 'sea_level_plot.png' was not created.")

    def test_plot_data(self):
        # Check if scatter plot uses correct data
        axes = plt.gcf().axes
        self.assertGreater(len(axes), 0, "No axes found in the plot.")
        ax = axes[0]
        scatters = ax.collections
        self.assertGreater(len(scatters), 0, "No scatter plot found.")

        # Verify scatter plot data
        scatter = scatters[0]
        x_data = scatter.get_offsets().data[:, 0]
        y_data = scatter.get_offsets().data[:, 1]
        self.assertTrue((x_data == self.data['Year']).all(), "X-axis data does not match 'Year' column.")
        self.assertTrue((y_data == self.data['CSIRO Adjusted Sea Level']).all(),
                        "Y-axis data does not match 'CSIRO Adjusted Sea Level' column.")

    def test_plot_lines(self):
        # Check if two lines of best fit are plotted
        axes = plt.gcf().axes
        self.assertGreater(len(axes), 0, "No axes found in the plot.")
        ax = axes[0]
        lines = ax.get_lines()
        self.assertEqual(len(lines), 2, "Expected two lines of best fit, but found a different number.")

        # Verify first line extends to 2050
        line1 = lines[0]
        x_data1 = line1.get_xdata()
        self.assertEqual(x_data1[-1], 2050, "First line of best fit does not extend to 2050.")

        # Verify second line starts from 2000 and extends to 2050
        line2 = lines[1]
        x_data2 = line2.get_xdata()
        self.assertGreaterEqual(x_data2[0], 2000, "Second line of best fit does not start from 2000 or later.")
        self.assertEqual(x_data2[-1], 2050, "Second line of best fit does not extend to 2050.")

    def test_plot_labels(self):
        # Check axis labels and title
        axes = plt.gcf().axes
        self.assertGreater(len(axes), 0, "No axes found in the plot.")
        ax = axes[0]
        self.assertEqual(ax.get_xlabel(), "Year", "X-axis label is not 'Year'.")
        self.assertEqual(ax.get_ylabel(), "Sea Level (inches)", "Y-axis label is not 'Sea Level (inches)'.")
        self.assertEqual(ax.get_title(), "Rise in Sea Level", "Plot title is not 'Rise in Sea Level'.")

    def test_plot_legend(self):
        # Check if legend is present
        axes = plt.gcf().axes
        self.assertGreater(len(axes), 0, "No axes found in the plot.")
        ax = axes[0]
        self.assertIsNotNone(ax.get_legend(), "No legend found in the plot.")

    def tearDown(self):
        plt.close('all')


if __name__ == '__main__':
    unittest.main()