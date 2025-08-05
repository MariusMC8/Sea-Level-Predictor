import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plt.figure(figsize=(15,5))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])
    

    # Create first line of best fit
    regression1 = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    slope1 = regression1.slope
    intercept1 = regression1.intercept
    x_vals1 = range(df['Year'].min(), 2051)
    y_vals1 = [slope1 * x + intercept1 for x in x_vals1]
    plt.plot(x_vals1, y_vals1, color='orange', label='Best fit line (all data)')

    # Create second line of best fit
    df_recent = df[df['Year'] >= 2000]
    regression2 = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    slope2 = regression2.slope
    intercept2 = regression2.intercept
    x_vals2 = range(2000, 2051)
    y_vals2 = [slope2 * x + intercept2 for x in x_vals2]
    plt.plot(x_vals2, y_vals2, color='red', label='Best fit line (2000 onwards)')


    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()