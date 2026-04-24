import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import numpy as np

# Import data
df = pd.read_csv('fcc-forum-pageviews.csv', index_col='Date', parse_dates=['Date'])

# Clean the data by removing top 2.5% and bottom 2.5%
q1 = df['value'].quantile(0.025)
q99 = df['value'].quantile(0.975)
df_clean = df[(df['value'] >= q1) & (df['value'] <= q99)]


def draw_line_plot():
    """Create line chart of daily page views"""
    # Make a copy
    df_line = df_clean.copy()
    
    # Create figure
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Plot line
    ax.plot(df_line.index, df_line['value'], color='blue', linewidth=1)
    
    # Set labels and title
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')
    
    # Format the plot
    fig.tight_layout()
    
    # Save image
    plt.savefig('line_plot.png')
    
    return fig


def draw_bar_plot():
    """Create bar chart showing average page views by month and year"""
    # Make a copy
    df_bar = df_clean.copy()
    
    # Create year and month columns
    df_bar['Year'] = df_bar.index.year
    df_bar['Month'] = df_bar.index.month
    
    # Group by year and month, calculate mean
    df_grouped = df_bar.groupby(['Year', 'Month'])['value'].mean().unstack()
    
    # Create figure
    fig, ax = plt.subplots(figsize=(14, 6))
    
    # Define month names (short labels)
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    # Create bar plot
    x = np.arange(len(df_grouped.index))
    width = 0.06
    
    for i, month in enumerate(df_grouped.columns):
        ax.bar(x + i * width, df_grouped[month], width, label=months[month - 1])
    
    # Set labels and title
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.set_xticks(x + width * 5.5)
    ax.set_xticklabels(df_grouped.index)
    ax.legend(title='Months', bbox_to_anchor=(1.05, 1), loc='upper left')
    
    # Format the plot
    fig.tight_layout()
    
    # Save image
    plt.savefig('bar_plot.png')
    
    return fig


def draw_box_plot():
    """Create box plots showing year-wise and month-wise distributions"""
    # Make a copy
    df_box = df_clean.copy()
    
    # Create year and month columns
    df_box['year'] = df_box.index.year
    df_box['month'] = df_box.index.month
    df_box['month_name'] = df_box['month'].map({
        1: 'Jan', 2: 'Feb', 3: 'Mar', 4: 'Apr', 5: 'May', 6: 'Jun',
        7: 'Jul', 8: 'Aug', 9: 'Sep', 10: 'Oct', 11: 'Nov', 12: 'Dec'
    })
    
    # Create figure with subplots
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    
    # Year-wise box plot
    sns.boxplot(data=df_box, x='year', y='value', ax=axes[0])
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')
    
    # Month-wise box plot
    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    sns.boxplot(data=df_box, x='month_name', y='value', ax=axes[1],
                order=month_order)
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')
    
    # Format the plot
    fig.tight_layout()
    
    # Save image
    plt.savefig('box_plot.png')
    
    return fig


if __name__ == '__main__':
    # Test the functions
    draw_line_plot()
    draw_bar_plot()
    draw_box_plot()
    plt.show()
