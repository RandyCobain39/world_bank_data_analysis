World Bank Data Analysis
This repository contains code, data, and documentation for analyzing World Bank socioeconomic datasets. The goal is to visualize relationships between selected development indicators using Python and Excel data, and to provide insights in a reproducible format.
📁 Repository Contents
File / Folder	Description
wbl_scatter_plot.py	Python script that creates a scatter plot visualization from World Bank data.
wbl copy.xlsx	Raw or intermediary dataset containing World Bank indicators used in analysis.
WBL.pdf	Final report or documentation summarizing findings and insights.
📌 Project Overview
World Bank development indicators provide socio-economic data across countries and over time. This project uses a subset of that data to explore relationships between key variables (e.g., GDP, population, health or other indicators) and visualizes them using a scatter plot. The included report explains methodologies, results, and insights.
Objectives
Load and preprocess World Bank data from Excel.
Produce exploratory visualizations (scatter plots) to reveal correlations.
Present findings in a professional documentation format.
🛠️ Setup & Usage
Requirements
This project requires:
Python 3.7 or higher
Python packages:
pandas
matplotlib or other visualization libraries depending on code
Others as needed (install via pip)
Clone Repository
git clone https://github.com/RandyCobain39/world_bank_data_analysis.git
cd world_bank_data_analysis
Install Dependencies
You can install required Python packages using:
pip install pandas matplotlib
(Add any other dependencies if wbl_scatter_plot.py uses them.)
Run the Analysis Script
python wbl_scatter_plot.py
The script reads the Excel dataset and produces scatter plot visualizations. Customize the script to adjust indicators or country filters.
📊 Example Plot
The primary output of this project is a scatter plot comparing selected World Bank indicators. You can modify the script to change which variables are plotted.
📄 Report
The file WBL.pdf contains a written summary of the project’s context, method, and key insights. Open the PDF to understand:
The rationale behind indicator selection
Interpretation of scatter plot results
Policy or development implications
📃 Data Description
The dataset wbl copy.xlsx is expected to include selected World Bank indicators (e.g., GDP per capita, life expectancy, population). Please review the header row in the spreadsheet to see:
Variable names
Country names
Year columns
If you plan to extend this dataset, download additional data from the World Bank Open Data API or the World Bank Data Catalog.
📈 Extensions & Next Steps
Potential improvements and additions:
Add more visualizations (line charts, bar charts, histograms).
Automate data download using the World Bank API.
Perform statistical analysis (correlation, regression).
Build interactive dashboards with Plotly or Streamlit.
📄 License & Attribution
Feel free to use, modify, and redistribute this code. Include appropriate credit if you build upon it.
