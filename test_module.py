import unittest
import pandas as pd
import matplotlib.pyplot as plt
import time_series_visualizer


class TimeSeriesVisualizeTests(unittest.TestCase):
    
    def setUp(self):
        # Load the data for testing
        self.df = pd.read_csv('fcc-forum-pageviews.csv')
    
    def test_data_cleaning(self):
        """Test that data cleaning removes appropriate percentiles"""
        # Import cleaned data from time_series_visualizer
        from time_series_visualizer import df_clean
        
        # Check that cleaned data has fewer rows than original
        self.assertLess(len(df_clean), len(self.df))
        
        # Check that no values exceed the 97.5th percentile or go below 2.5th
        q1 = self.df['value'].quantile(0.025)
        q99 = self.df['value'].quantile(0.975)
        self.assertTrue((df_clean['value'] >= q1).all())
        self.assertTrue((df_clean['value'] <= q99).all())
    
    def test_line_plot(self):
        """Test line plot creation"""
        fig = time_series_visualizer.draw_line_plot()
        self.assertIsNotNone(fig)
        # Check if the plot has the correct title
        self.assertEqual(fig.axes[0].get_title(), 'Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    
    def test_bar_plot(self):
        """Test bar plot creation"""
        fig = time_series_visualizer.draw_bar_plot()
        self.assertIsNotNone(fig)
        # Check if the plot has legend
        legend = fig.axes[0].get_legend()
        self.assertIsNotNone(legend)
    
    def test_box_plot(self):
        """Test box plot creation"""
        fig = time_series_visualizer.draw_box_plot()
        self.assertIsNotNone(fig)
        # Check if there are two subplots
        self.assertEqual(len(fig.axes), 2)


if __name__ == '__main__':
    unittest.main()
