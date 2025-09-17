# Stock Market Analysis Case Study

A comprehensive Python-based stock market analysis tool that performs 10 different analytical tasks on stock market data, providing insights into performance, volatility, market capitalization, and trading patterns.

## 📊 Overview

This project analyzes stock market data across multiple dimensions including:
- Stock performance and returns analysis
- Sector-wise volatility patterns
- Market capitalization milestones
- Trading volume distributions
- Price extremes and momentum analysis
- Small-cap vs Large-cap comparisons
- Transaction fee calculations

## 🚀 Features

### Analysis Tasks Covered

1. **Top Performing Stocks** - Identifies top 5 stocks with highest average monthly returns
2. **Volatility Analysis** - Finds months with highest volatility for each sector
3. **Market Cap Milestones** - Tracks when sectors first crossed ₹10,000 crore market cap
4. **Sector Volume Comparison** - Identifies sectors with lowest trading volume contribution
5. **Price Extremes** - Finds highest and lowest price months for each stock
6. **Cap Size Comparison** - Compares small-cap vs large-cap stock performance
7. **Momentum Growth** - Identifies highest month-over-month growth in January 2020
8. **Weekend Effect** - Analyzes weekend trading patterns (simulated)
9. **Early Riser Stocks** - Finds stocks that doubled fastest from initial price
10. **Transaction Fee Analysis** - Calculates monthly exchange profits from fees

### Key Features

- **Realistic Data Generation**: Creates synthetic but realistic stock market data
- **Comprehensive Analysis**: 10 different analytical perspectives
- **Professional Visualizations**: Charts and graphs using matplotlib and seaborn
- **Detailed Reporting**: Comprehensive results with statistical insights
- **Modular Design**: Each analysis can be run independently
- **Error Handling**: Robust error handling and data validation

## 📋 Requirements

- Python 3.7+
- pandas >= 1.5.0
- numpy >= 1.21.0
- matplotlib >= 3.5.0
- seaborn >= 0.11.0
- openpyxl >= 3.0.0 (for Excel file creation)
- xlsxwriter >= 3.0.0 (for advanced Excel formatting and charts)

## 📁 Project Structure

```
stock-market-analysis/
├── StockAnalysis.py          # Main analysis script containing the StockMarketAnalyzer class
├── Stock_Market_Analysis_Report.xlsx  # Generated Excel report (created after running the script)
├── requirements.txt          # Python package dependencies
└── venv/                     # Python virtual environment (not tracked in version control)
```

## 🛠️ Installation

1. **Clone or download the project files**
   ```bash
   # Download the files to your local machine
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the analysis**
   ```bash
   python stock_analysis.py
   ```

4. **Check the output**
   - Console output will show real-time analysis results
   - Excel file `Stock_Market_Analysis_Report.xlsx` will be created automatically
   - Open the Excel file to view detailed results and embedded charts

## 📈 Dataset Structure

The analysis works with stock market data containing the following columns:

| Column | Type | Description |
|--------|------|-------------|
| Date | Date | Trading date |
| Ticker | String | Stock ticker symbol |
| Open | Float | Opening price |
| Close | Float | Closing price |
| High | Float | Highest price during the day |
| Low | Float | Lowest price during the day |
| Volume | Integer | Total shares traded |
| Sector | String | Company sector |

### Sample Tickers Analyzed

- **Technology**: AAPL, MSFT, GOOGL, META, NVDA
- **Financial**: JPM, V
- **Healthcare**: JNJ
- **Automotive**: TSLA
- **E-commerce**: AMZN

## 🔍 Analysis Details

### 1. Top Performing Stocks
- Calculates average monthly returns for each stock
- Identifies top 5 performers
- Shows percentage contribution to overall market returns
- Includes bar chart and pie chart visualizations

### 2. Volatility Analysis
- Calculates standard deviation of daily returns by month and sector
- Identifies highest volatility periods
- Provides sector-wise volatility comparison

### 3. Market Cap Milestones
- Tracks when each sector first crossed ₹10,000 crore market cap
- Market cap calculated as Close × Volume
- Shows milestone crossing dates and values

### 4. Sector Volume Comparison
- Analyzes trading volume distribution across sectors
- Identifies sector with lowest volume contribution
- Includes pie chart visualization

### 5. Price Extremes
- Finds highest and lowest price months for each stock
- Calculates price difference percentages
- Ranks stocks by price volatility

### 6. Small-cap vs Large-cap Analysis
- Classifies stocks based on median market cap
- Compares monthly performance contributions
- Shows relative performance patterns

### 7. Momentum Growth
- Focuses on January 2020 performance
- Identifies highest month-over-month growth
- Shows sector-wise momentum leaders

### 8. Weekend Effect
- Simulates weekend trading data
- Analyzes value per transaction ratios
- Identifies most active weekend traders

### 9. Early Riser Stocks
- Tracks stocks that doubled fastest from initial price
- Shows days to double for each sector's fastest performer
- Identifies momentum leaders

### 10. Transaction Fee Analysis
- Assumes 0.1% transaction fee
- Calculates monthly exchange profits
- Shows profit trends over time

## 📊 Output

The script generates both console output and a comprehensive Excel report:

### Console Output
1. **Real-time Analysis**: Detailed results displayed during execution
2. **Progress Updates**: Status messages for each analysis task
3. **Summary Statistics**: Key metrics and performance indicators

### Excel Report (`Stock_Market_Analysis_Report.xlsx`)
The script automatically generates a comprehensive Excel file with:

1. **Separate Sheets**: Each of the 10 analysis tasks gets its own sheet
2. **Embedded Charts**: Visualizations are directly embedded in relevant sheets
3. **Formatted Data**: Professional formatting with headers and number formats
4. **Summary Sheet**: Overview of all analysis tasks with descriptions

#### Excel Sheet Structure:
- `Summary` - Overview of all analysis tasks
- `Task1_Top_Performers` - Top 5 performing stocks with bar chart
- `Task2_Volatility` - Sector volatility analysis with visualization
- `Task3_MarketCap_Milestones` - Market cap milestone tracking
- `Task4_Volume_Comparison` - Sector volume distribution with pie chart
- `Task5_Price_Extremes` - Price extremes for each stock
- `Task6_Cap_Comparison` - Small-cap vs Large-cap analysis
- `Task7_Momentum_Growth` - January 2020 momentum analysis
- `Task8_Weekend_Effect` - Weekend trading patterns
- `Task9_Early_Risers` - Fastest doubling stocks by sector
- `Task10_Transaction_Fees` - Monthly fee profits with trend chart

### Sample Output Structure

```
📈 Task 1: Top Performing Stocks Analysis
==================================================
  Ticker  Avg_Monthly_Return_Pct  Contribution_Pct
0   AAPL                    2.45              18.7
1   MSFT                    2.12              16.2
...

📊 Task 2: Volatility Analysis by Sector
==================================================
    Sector        Month  Volatility_Pct
0  Technology  2021-03            4.23
...
```

## 🎯 Learning Outcomes

This project demonstrates:

- **Date Functions**: Month/year extraction, trading day calculations
- **Aggregate Functions**: Average, sum, standard deviation, percentages
- **Ranking Functions**: Top N performers, sector rankings
- **Window Functions**: Cumulative returns, moving patterns
- **Business Insights**: Sector performance, volatility, trading behavior

## 🔧 Customization

### Modify Analysis Parameters

```python
# Change date range
analyzer.generate_stock_data(start_date='2019-01-01', end_date='2024-12-31')

# Adjust market cap milestone
analyzer.task3_market_cap_milestone(milestone_amount=5000000000)  # 5 billion

# Change transaction fee rate
analyzer.task10_transaction_fee_analysis(fee_rate=0.002)  # 0.2% fee
```

### Add New Tickers

```python
# Modify the tickers list in StockMarketAnalyzer class
self.tickers = ['AAPL', 'MSFT', 'GOOGL', 'YOUR_TICKER']
self.sectors = {
    'AAPL': 'Technology',
    'YOUR_TICKER': 'Your_Sector'
}
```

## 📝 Notes

- Data is synthetically generated but follows realistic market patterns
- All calculations use standard financial formulas
- Visualizations automatically display during execution
- Results are sorted and formatted for easy interpretation

## 🤝 Contributing

Feel free to:
- Add new analysis tasks
- Improve visualizations
- Enhance data generation algorithms
- Add real data integration capabilities

## 📄 License

This project is for educational and analytical purposes.

---

**Happy Analyzing! 📈**# Edulyt-India-Project-3
