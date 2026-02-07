#!/usr/bin/env python3
"""
Women, Business and the Law (WBL) Data Visualization
Interactive Time Series Scatter Plot

This script creates an interactive scatter plot comparing USA, Nepal, and Average
across 8 WBL pillars from 1971-2020.

Usage:
    python wbl_scatter_plot.py

Requirements:
    pip install pandas plotly openpyxl
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os


def load_and_process_data(excel_path="wbl copy.xlsx"):
    """
    Load data from Excel file and process it into tidy format.
    
    Args:
        excel_path: Path to the Excel file
        
    Returns:
        DataFrame with columns: Year, Country, Pillar, Score
    """
    # Read the Pillar Summary sheet
    df_raw = pd.read_excel(excel_path, sheet_name="Pillar Summary", header=None)
    print(f"Raw data shape: {df_raw.shape}")
    
    # Extract header row and pillar names
    header_row = df_raw.iloc[0]
    pillar_names = [col.replace('Average of ', '').strip() for col in header_row[1:]]
    print(f"Pillars found: {pillar_names}")
    
    # Parse data rows
    data_rows = []
    current_year = None
    
    for idx in range(1, len(df_raw)):
        row = df_raw.iloc[idx]
        first_col = str(row[0])
        
        # Check if it's a year marker (average row)
        if first_col.isdigit() and 1970 <= int(first_col) <= 2030:
            current_year = int(first_col)
            # Extract average scores for this year
            for i, pillar in enumerate(pillar_names):
                score = row[i + 1]
                if pd.notna(score):
                    data_rows.append({
                        'Year': current_year,
                        'Country': 'Average',
                        'Pillar': pillar,
                        'Score': float(score)
                    })
        # Check if it's a country data row (NPL or USA)
        elif first_col.startswith('NPL') or first_col.startswith('USA'):
            country_code = first_col[:3]
            country = 'Nepal' if country_code == 'NPL' else 'USA'
            
            # Extract scores for each pillar
            for i, pillar in enumerate(pillar_names):
                score = row[i + 1]
                if pd.notna(score):
                    data_rows.append({
                        'Year': current_year,
                        'Country': country,
                        'Pillar': pillar,
                        'Score': float(score)
                    })
    
    # Create tidy dataframe
    df_tidy = pd.DataFrame(data_rows)
    print(f"\nProcessed data shape: {df_tidy.shape}")
    print(f"Year range: {df_tidy['Year'].min()} - {df_tidy['Year'].max()}")
    print(f"Countries: {df_tidy['Country'].unique()}")
    print(f"Pillars: {df_tidy['Pillar'].unique()}")
    
    return df_tidy


def create_scatter_plot(df_tidy):
    """
    Create an interactive scatter plot with dropdown and year range slider.
    
    Args:
        df_tidy: DataFrame with columns Year, Country, Pillar, Score
        
    Returns:
        Plotly Figure object
    """
    # Color scheme for countries (added Average)
    country_colors = {'USA': '#1f77b4', 'Nepal': '#ff7f0e', 'Average': '#2ca02c'}
    
    # Symbol mapping for pillars
    pillar_symbols = {
        'MOBILITY': 'circle',
        'WORKPLACE': 'diamond',
        'PAY': 'square',
        'MARRIAGE': 'cross',
        'PARENTHOOD': 'x',
        'ENTREPRENEURSHIP': 'triangle-up',
        'ASSETS': 'triangle-down',
        'PENSION': 'star'
    }
    
    # Get unique pillars
    pillars = df_tidy['Pillar'].unique()
    
    # Create figure
    fig = go.Figure()
    
    # Add legend-only traces for PILLARS (to show symbols in legend)
    for i, pillar in enumerate(pillars):
        fig.add_trace(
            go.Scatter(
                x=[None],
                y=[None],
                mode='markers',
                name=pillar,
                marker=dict(
                    color='gray',
                    symbol=pillar_symbols[pillar],
                    size=12,
                    line=dict(width=1, color='black')
                ),
                legendgroup='pillars',
                showlegend=True,
                hoverinfo='skip'
            )
        )
    
    # Add legend-only traces for COUNTRIES (to show colors in legend)
    for country in ['USA', 'Nepal', 'Average']:
        fig.add_trace(
            go.Scatter(
                x=[None],
                y=[None],
                mode='markers',
                name=country,
                marker=dict(
                    color=country_colors[country],
                    symbol='circle',
                    size=12,
                    line=dict(width=1, color='black')
                ),
                legendgroup='countries',
                showlegend=True,
                hoverinfo='skip'
            )
        )
    
    # Calculate the offset for actual data traces
    legend_trace_count = len(pillars) + 3  # 8 pillars + 3 countries
    
    # Create actual data traces for each pillar-country combination
    trace_index = 0
    pillar_trace_map = {}  # Map pillar to trace indices
    
    for i, pillar in enumerate(pillars):
        pillar_trace_map[pillar] = []
        
        for j, country in enumerate(['USA', 'Nepal', 'Average']):
            df_subset = df_tidy[(df_tidy['Pillar'] == pillar) & (df_tidy['Country'] == country)]
            actual_trace_idx = legend_trace_count + trace_index
            pillar_trace_map[pillar].append(actual_trace_idx)
            
            # Determine line style: Average = dashed, USA = solid, Nepal = dotted
            if country == 'Average':
                line_dash = 'dash'
            elif country == 'Nepal':
                line_dash = 'dot'
            else:  # USA
                line_dash = 'solid'
            
            fig.add_trace(
                go.Scatter(
                    x=df_subset['Year'],
                    y=df_subset['Score'],
                    mode='lines+markers',
                    name=f"{pillar} - {country}",
                    marker=dict(
                        color=country_colors[country],
                        symbol=pillar_symbols[pillar],
                        size=11,
                        line=dict(width=1.5, color='white')
                    ),
                    line=dict(
                        color=country_colors[country],
                        width=2,
                        dash=line_dash
                    ),
                    opacity=0.8,
                    showlegend=False,
                    hovertemplate=f"<b>{pillar} ({country})</b><br>Year: %{{x}}<br>Score: %{{y:.1f}}<extra></extra>",
                    visible=True
                )
            )
            trace_index += 1
    
    # Create dropdown buttons for pillar selection
    dropdown_buttons = []
    total_data_traces = len(pillars) * 3  # Now 3 countries per pillar
    
    # "All Pillars" button - shows all data traces
    all_visible = [True] * legend_trace_count + [True] * total_data_traces
    dropdown_buttons.append(dict(
        label='All Pillars',
        method='update',
        args=[{'visible': all_visible},
              {'title': 'WBL Scores: All Pillars (USA vs Nepal vs Average)'}]
    ))
    
    # Individual pillar buttons
    for pillar in pillars:
        visibility = [True] * legend_trace_count + [False] * total_data_traces
        # Make only this pillar's traces visible
        for trace_idx in pillar_trace_map[pillar]:
            if trace_idx < len(visibility):
                visibility[trace_idx] = True
        
        dropdown_buttons.append(dict(
            label=pillar,
            method='update',
            args=[{'visible': visibility},
                  {'title': f'WBL Scores: {pillar} (USA vs Nepal vs Average)'}]
        ))
    
    # Update layout
    fig.update_layout(
        title='WBL Scores: All Pillars (USA vs Nepal vs Average)',
        xaxis_title='Year',
        yaxis_title='Score',
        yaxis=dict(range=[0, 105]),
        hovermode='closest',
        # Legend configuration
        legend=dict(
            title=dict(text='<b>Legend</b>'),
            yanchor="top",
            y=0.99,
            xanchor="left",
            x=1.02,
            bgcolor='rgba(255, 255, 255, 0.9)',
            bordercolor='lightgray',
            borderwidth=1,
            groupclick="toggleitem"
        ),
        # Dropdown menu
        updatemenus=[dict(
            active=0,
            buttons=dropdown_buttons,
            direction="down",
            showactive=True,
            x=0.1,
            xanchor="left",
            y=1.15,
            yanchor="top",
            pad={"r": 10, "t": 10},
            bgcolor='lightgray'
        )],
        # Range slider for years (default to last decade: 2010-2020)
        xaxis=dict(
            rangeslider=dict(visible=True),
            range=[2010, 2020]
        ),
        # Add annotation for dropdown
        annotations=[dict(
            text="Select Pillar:",
            showarrow=False,
            x=0,
            y=1.12,
            xref="paper",
            yref="paper",
            font=dict(size=12)
        )],
        height=650,
        width=1100
    )
    
    return fig


def create_side_by_side_plot(df_tidy):
    """
    Create a side-by-side comparison plot showing all pillars for all countries.
    
    Args:
        df_tidy: DataFrame with columns Year, Country, Pillar, Score
        
    Returns:
        Plotly Figure object
    """
    # Color scheme for pillars
    pillar_colors = {
        'MOBILITY': '#1f77b4',
        'WORKPLACE': '#ff7f0e',
        'PAY': '#2ca02c',
        'MARRIAGE': '#d62728',
        'PARENTHOOD': '#9467bd',
        'ENTREPRENEURSHIP': '#8c564b',
        'ASSETS': '#e377c2',
        'PENSION': '#7f7f7f'
    }
    
    # Line styles for countries
    country_line_styles = {'USA': 'solid', 'Nepal': 'dot', 'Average': 'dash'}
    
    pillars = df_tidy['Pillar'].unique()
    
    fig = make_subplots(
        rows=1, cols=3,
        subplot_titles=('USA - All Pillars', 'Nepal - All Pillars', 'Average - All Pillars'),
        shared_yaxes=True
    )
    
    # Add traces for each country
    for col_idx, country in enumerate(['USA', 'Nepal', 'Average'], 1):
        for pillar in pillars:
            df_country = df_tidy[(df_tidy['Pillar'] == pillar) & (df_tidy['Country'] == country)]
            fig.add_trace(
                go.Scatter(
                    x=df_country['Year'],
                    y=df_country['Score'],
                    mode='lines+markers',
                    name=pillar,
                    marker=dict(color=pillar_colors[pillar], size=7),
                    line=dict(color=pillar_colors[pillar], width=2, dash=country_line_styles[country]),
                    opacity=0.7,
                    legendgroup=pillar,
                    showlegend=(col_idx == 1),  # Only show legend for first subplot
                    hovertemplate=f"<b>{pillar} ({country})</b><br>Year: %{{x}}<br>Score: %{{y:.1f}}<extra></extra>"
                ),
                row=1, col=col_idx
            )
    
    fig.update_layout(
        title='WBL Scores Comparison: USA vs Nepal vs Average (All Pillars)',
        height=500,
        width=1400,
        legend=dict(
            title=dict(text='<b>Pillars</b>'),
            yanchor="top",
            y=0.99,
            xanchor="left",
            x=1.02
        ),
        xaxis=dict(rangeslider=dict(visible=True), range=[2010, 2020]),
        xaxis2=dict(rangeslider=dict(visible=True), range=[2010, 2020]),
        xaxis3=dict(rangeslider=dict(visible=True), range=[2010, 2020]),
        yaxis=dict(range=[0, 105], title='Score'),
        yaxis2=dict(title='Score'),
        yaxis3=dict(title='Score')
    )
    
    return fig


def main():
    """Main function to run the visualization."""
    # Check if file exists
    excel_file = "wbl copy.xlsx"
    if not os.path.exists(excel_file):
        print(f"Error: {excel_file} not found in current directory.")
        print(f"Current directory: {os.getcwd()}")
        return
    
    # Load and process data
    print("Loading data...")
    df_tidy = load_and_process_data(excel_file)
    
    # Create main interactive scatter plot
    print("\nCreating main scatter plot...")
    fig1 = create_scatter_plot(df_tidy)
    
    # Save to HTML file
    output_file1 = "wbl_scatter_plot.html"
    fig1.write_html(output_file1)
    print(f"✓ Saved main plot to: {output_file1}")
    
    # Create side-by-side comparison plot
    print("\nCreating side-by-side comparison plot...")
    fig2 = create_side_by_side_plot(df_tidy)
    
    # Save to HTML file
    output_file2 = "wbl_comparison_plot.html"
    fig2.write_html(output_file2)
    print(f"✓ Saved comparison plot to: {output_file2}")
    
    # Show the plot (opens in browser)
    print("\nOpening main plot in browser...")
    fig1.show()
    
    print("\n" + "="*60)
    print("Visualization Complete!")
    print("="*60)
    print(f"\nGenerated files:")
    print(f"  1. {output_file1} - Interactive scatter plot with dropdown")
    print(f"  2. {output_file2} - Side-by-side comparison view")
    print(f"\nFeatures:")
    print(f"  • 8 WBL pillars: {', '.join(df_tidy['Pillar'].unique())}")
    print(f"  • Time range: {df_tidy['Year'].min()}-{df_tidy['Year'].max()}")
    print(f"  • Countries: {', '.join(df_tidy['Country'].unique())}")
    print(f"  • Interactive dropdown to select pillars")
    print(f"  • Year range slider (default: 2010-2020)")
    print(f"  • Legend with pillar symbols and country colors")
    print(f"  • Three line styles: USA (solid), Nepal (dotted), Average (dashed)")


if __name__ == "__main__":
    main()
