import unittest
import time_series_visualizer

# Run tests (imported from test_module.py)
if __name__ == '__main__':
    # Import test module if it exists
    try:
        import test_module
        loader = unittest.TestLoader()
        suite = loader.loadTestsFromModule(test_module)
        runner = unittest.TextTestRunner(verbosity=2)
        runner.run(suite)
    except ImportError:
        print("test_module.py not found. Running visualization functions directly...")
        
        # Test the functions
        print("Drawing line plot...")
        time_series_visualizer.draw_line_plot()
        
        print("Drawing bar plot...")
        time_series_visualizer.draw_bar_plot()
        
        print("Drawing box plot...")
        time_series_visualizer.draw_box_plot()
        
        print("All plots created successfully!")
