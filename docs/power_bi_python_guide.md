# Using Python in Power BI

This guide explains how to integrate Python with Power BI for data preparation, custom visuals, and more.

## Prerequisites
- Power BI Desktop installed (free from [powerbi.microsoft.com](https://powerbi.microsoft.com)).
- Python 3.6+ installed and configured in Power BI (see [python_setup.md](python_setup.md)).
- Required libraries: Install via `pip install pandas matplotlib seaborn`.

## Enabling Python in Power BI
1. Open Power BI Desktop.
2. Go to **File > Options and Settings > Options > Python scripting**.
3. Select your Python installation path (e.g., `C:\Python311\python.exe`).
4. Restart Power BI if prompted.

## Using Python in Power Query (Data Transformation)
1. Load data into Power BI (e.g., from Excel, CSV, or database).
2. In the Power Query Editor (**Home > Edit Queries**), select a query.
3. Go to **Home > Run Python Script**.
4. Enter a Python script to transform data. Example:
   ```python
   import pandas as pd

   # 'dataset' is the input DataFrame from Power BI
   dataset['NewColumn'] = dataset['ExistingColumn'] * 2
   ```
5. The output DataFrame is returned to Power Query. Load it into your model.

## Creating Custom Python Visuals
1. In Power BI Desktop, go to **Visualizations pane > Get more visuals > From AppSource**.
2. Search for and install the "Python visual" (or use the built-in one if available).
3. Drag fields into the visual.
4. Edit the Python script in the visual editor. Example for a swarmplot:
   ```python
   import seaborn as sns
   import matplotlib.pyplot as plt

   sns.swarmplot(x="Category", y="Value", data=dataset)
   ```
5. The visual renders automatically—no need for `plt.show()`.

### Modifying Python Visuals
To customize visuals (e.g., background, colors, sizes), modify the Python script or use Power BI's visual formatting options.

#### Making the Background Transparent
- **In Python Script**: Add `plt.figure(facecolor='none')` before your plot to make the figure background transparent. Example:
  ```python
  import seaborn as sns
  import matplotlib.pyplot as plt

  plt.figure(facecolor='none')  # Makes background transparent
  sns.swarmplot(x="Category", y="Value", data=dataset)
  ```
- **In Power BI Visual Settings**: Select the visual, go to **Format > Visual > Background > Transparency** (set to 0% for full transparency). This affects the visual container, not just the plot.
- **Note**: Combine both for best results. If the plot still shows a background, ensure no conflicting styles.

### Tips for Python Visuals
- Use `dataset` as the input DataFrame (provided by Power BI).
- Ensure column names match your data (case-sensitive).
- For plots, matplotlib/seaborn handle rendering.
- Common libraries: pandas, matplotlib, seaborn, numpy.

## Running Python Scripts in Power BI Service (Cloud)
- Publish reports with Python elements to Power BI Service.
- Use an On-Premises Data Gateway for local Python execution.
- Some features (e.g., script editing) are limited to Desktop.

## Troubleshooting
- **Error: 'plt' not defined**: Ensure correct import: `import matplotlib.pyplot as plt`.
- **Libraries not found**: Install via `pip install <library>` and restart Power BI.
- **Data issues**: Check dataset columns and types in the visual editor.
- **Performance**: Python can be slow for large datasets—use for complex logic only.

For more details, see Microsoft's docs: [learn.microsoft.com/en-us/power-bi/connect-data/desktop-python-scripts](https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-python-scripts).