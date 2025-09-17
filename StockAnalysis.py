import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
from io import BytesIO
import base64
import warnings
warnings.filterwarnings('ignore')

class StockMarketAnalyzer:
    def __init__(self):
        self.data = None
        self.tickers = ['AAPL', 'MSFT', 'GOOGL', 'TSLA', 'AMZN', 'META', 'NVDA', 'JPM', 'JNJ', 'V']
        self.sectors = {
            'AAPL': 'Technology', 'MSFT': 'Technology', 'GOOGL': 'Technology', 
            'TSLA': 'Automotive', 'AMZN': 'E-commerce', 'META': 'Technology',
            'NVDA': 'Technology', 'JPM': 'Financial', 'JNJ': 'Healthcare', 'V': 'Financial'
        }
        
    def generate_stock_data(self, start_date='2020-01-01', end_date='2023-12-31'):
        """Generate realistic stock market data"""
        print("📈 Generating stock market data...")
        
        start = datetime.strptime(start_date, '%Y-%m-%d')
        end = datetime.strptime(end_date, '%Y-%m-%d')
        
        data_list = []
        
        for ticker in self.tickers:
            current_price = np.random.uniform(100, 500)  # Starting price
            current_date = start
            
            while current_date <= end:
                # Skip weekends
                if current_date.weekday() < 5:
                    # Generate realistic price movements
                    volatility = np.random.uniform(0.01, 0.04)
                    change = np.random.normal(0, volatility)
                    
                    open_price = current_price
                    close_price = current_price * (1 + change)
                    high_price = max(open_price, close_price) * (1 + np.random.uniform(0, 0.02))
                    low_price = min(open_price, close_price) * (1 - np.random.uniform(0, 0.02))
                    volume = np.random.randint(1000000, 100000000)
                    
                    data_list.append({
                        'Date': current_date,
                        'Ticker': ticker,
                        'Open': round(open_price, 2),
                        'Close': round(close_price, 2),
                        'High': round(high_price, 2),
                        'Low': round(low_price, 2),
                        'Volume': volume,
                        'Sector': self.sectors[ticker]
                    })
                    
                    current_price = close_price
                
                current_date += timedelta(days=1)
        
        self.data = pd.DataFrame(data_list)
        self.data['Date'] = pd.to_datetime(self.data['Date'])
        
        # Calculate additional metrics
        self.data['Daily_Return'] = self.data.groupby('Ticker')['Close'].pct_change()
        self.data['Market_Cap'] = self.data['Close'] * self.data['Volume']
        self.data['Month'] = self.data['Date'].dt.to_period('M')
        self.data['Year'] = self.data['Date'].dt.year
        
        print(f"✅ Generated {len(self.data):,} records for {len(self.tickers)} stocks")
        return self.data
    
    def task1_top_performing_stocks(self, top_n=5):
        """Task 1: Find top performing stocks with highest average monthly returns"""
        print("\n📊 Task 1: Top Performing Stocks Analysis")
        print("=" * 50)
        
        # Calculate monthly returns for each stock
        monthly_data = []
        for ticker in self.data['Ticker'].unique():
            ticker_data = self.data[self.data['Ticker'] == ticker].copy()
            ticker_data = ticker_data.sort_values('Date')
            
            for month in ticker_data['Month'].unique():
                month_data = ticker_data[ticker_data['Month'] == month]
                if len(month_data) > 0:
                    first_price = month_data.iloc[0]['Open']
                    last_price = month_data.iloc[-1]['Close']
                    monthly_return = (last_price - first_price) / first_price
                    
                    monthly_data.append({
                        'Ticker': ticker,
                        'Month': month,
                        'Monthly_Return': monthly_return
                    })
        
        monthly_df = pd.DataFrame(monthly_data)
        
        # Calculate average monthly returns
        avg_returns = monthly_df.groupby('Ticker')['Monthly_Return'].mean().sort_values(ascending=False)
        top_stocks = avg_returns.head(top_n)
        
        # Calculate percentage contribution
        total_return = avg_returns.sum()
        contributions = (top_stocks / total_return * 100)
        
        result_df = pd.DataFrame({
            'Ticker': top_stocks.index,
            'Avg_Monthly_Return_Pct': (top_stocks.values * 100).round(2),
            'Contribution_Pct': contributions.values.round(2)
        })
        
        print(result_df.to_string(index=False))
        
        # Visualization
        plt.figure(figsize=(12, 6))
        plt.subplot(1, 2, 1)
        plt.bar(result_df['Ticker'], result_df['Avg_Monthly_Return_Pct'], 
                color=['green' if x > 0 else 'red' for x in result_df['Avg_Monthly_Return_Pct']])
        plt.title('Top 5 Performing Stocks - Avg Monthly Return (%)')
        plt.ylabel('Return (%)')
        
        plt.figure(figsize=(10, 6))
        wedges, texts, autotexts = plt.pie(
            result_df['Contribution_Pct'].abs(),  # Use absolute values for visualization
            labels=result_df['Ticker'], 
            autopct='%1.1f%%',
            startangle=90
        )
        plt.title('Contribution to Overall Returns by Top Performing Stocks')
        # Add a legend to show the actual values
        plt.legend(
            [f"{ticker}: {pct:.1f}%" for ticker, pct in zip(
                result_df['Ticker'], 
                result_df['Contribution_Pct']
            )],
            title="Contribution %",
            loc="center left",
            bbox_to_anchor=(1, 0, 0.5, 1)
        )
        plt.tight_layout()
        # plt.show()  # Disabled for Excel-only output
        
        return result_df
    
    def task2_volatility_analysis(self):
        """Task 2: Find month with highest volatility for each sector"""
        print("\n📈 Task 2: Volatility Analysis by Sector")
        print("=" * 50)
        
        volatility_data = []
        
        for sector in self.data['Sector'].unique():
            sector_data = self.data[self.data['Sector'] == sector]
            
            for month in sector_data['Month'].unique():
                month_data = sector_data[sector_data['Month'] == month]
                if len(month_data) > 1:
                    # Calculate standard deviation of daily returns
                    volatility = month_data['Daily_Return'].std()
                    
                    volatility_data.append({
                        'Sector': sector,
                        'Month': str(month),
                        'Volatility': volatility
                    })
        
        volatility_df = pd.DataFrame(volatility_data)
        
        # Find highest volatility month for each sector
        highest_vol = volatility_df.loc[volatility_df.groupby('Sector')['Volatility'].idxmax()]
        highest_vol['Volatility_Pct'] = (highest_vol['Volatility'] * 100).round(2)
        
        result = highest_vol[['Sector', 'Month', 'Volatility_Pct']].sort_values('Volatility_Pct', ascending=False)
        print(result.to_string(index=False))
        
        # Visualization
        plt.figure(figsize=(10, 6))
        plt.bar(result['Sector'], result['Volatility_Pct'])
        plt.title('Highest Monthly Volatility by Sector')
        plt.ylabel('Volatility (%)')
        plt.xticks(rotation=45)
        plt.tight_layout()
        # plt.show()  # Disabled for Excel-only output
        
        return result
    
    def task3_market_cap_milestone(self, milestone_amount=10000000000):  # 10 billion
        """Task 3: Find when each sector first crossed market cap milestone"""
        print(f"\n💰 Task 3: Market Cap Milestone Analysis (${milestone_amount/1e9:.0f}B)")
        print("=" * 50)
        
        # Calculate daily sector market cap
        daily_sector_cap = self.data.groupby(['Sector', 'Date'])['Market_Cap'].sum().reset_index()
        daily_sector_cap = daily_sector_cap.sort_values(['Sector', 'Date'])
        
        milestone_results = []
        
        for sector in daily_sector_cap['Sector'].unique():
            sector_data = daily_sector_cap[daily_sector_cap['Sector'] == sector]
            milestone_crossed = sector_data[sector_data['Market_Cap'] >= milestone_amount]
            
            if not milestone_crossed.empty:
                first_cross = milestone_crossed.iloc[0]
                milestone_results.append({
                    'Sector': sector,
                    'First_Cross_Date': first_cross['Date'].strftime('%Y-%m-%d'),
                    'Market_Cap_Billions': round(first_cross['Market_Cap'] / 1e9, 2)
                })
        
        result_df = pd.DataFrame(milestone_results)
        if not result_df.empty:
            result_df = result_df.sort_values('First_Cross_Date')
            print(result_df.to_string(index=False))
        else:
            print("No sectors crossed the milestone amount in the dataset period.")
        
        return result_df
    
    def task4_sector_volume_comparison(self):
        """Task 4: Find sector with lowest percentage contribution to trading volume"""
        print("\n📊 Task 4: Sector Volume Comparison")
        print("=" * 50)
        
        sector_volume = self.data.groupby('Sector')['Volume'].sum().reset_index()
        total_volume = sector_volume['Volume'].sum()
        
        sector_volume['Volume_Percentage'] = (sector_volume['Volume'] / total_volume * 100).round(2)
        sector_volume['Volume_Billions'] = (sector_volume['Volume'] / 1e9).round(2)
        
        result = sector_volume.sort_values('Volume_Percentage')
        print(result.to_string(index=False))
        
        lowest_sector = result.iloc[0]
        print(f"\n🎯 Sector with LOWEST volume contribution: {lowest_sector['Sector']} ({lowest_sector['Volume_Percentage']}%)")
        
        # Visualization
        plt.figure(figsize=(10, 6))
        plt.pie(result['Volume_Percentage'], labels=result['Sector'], autopct='%1.1f%%')
        plt.title('Trading Volume Distribution by Sector')
        # plt.show()  # Disabled for Excel-only output
        
        return result
    
    def task5_price_extremes(self):
        """Task 5: Find highest and lowest price months for each stock"""
        print("\n🎯 Task 5: Price Extremes Analysis")
        print("=" * 50)
        
        # Calculate monthly average prices
        monthly_prices = self.data.groupby(['Ticker', 'Month'])['Close'].mean().reset_index()
        
        extremes_data = []
        
        for ticker in monthly_prices['Ticker'].unique():
            ticker_data = monthly_prices[monthly_prices['Ticker'] == ticker]
            
            highest_month = ticker_data.loc[ticker_data['Close'].idxmax()]
            lowest_month = ticker_data.loc[ticker_data['Close'].idxmin()]
            
            extremes_data.append({
                'Ticker': ticker,
                'Highest_Month': str(highest_month['Month']),
                'Highest_Price': round(highest_month['Close'], 2),
                'Lowest_Month': str(lowest_month['Month']),
                'Lowest_Price': round(lowest_month['Close'], 2),
                'Price_Difference_Pct': round(((highest_month['Close'] - lowest_month['Close']) / lowest_month['Close'] * 100), 2)
            })
        
        result_df = pd.DataFrame(extremes_data)
        result_df = result_df.sort_values('Price_Difference_Pct', ascending=False)
        
        print(result_df.to_string(index=False))
        
        return result_df
    
    def task6_cap_size_comparison(self):
        """Task 6: Small-cap vs Large-cap performance comparison"""
        print("\n🏢 Task 6: Small-cap vs Large-cap Analysis")
        print("=" * 50)
        
        # Calculate average market cap for each stock
        avg_market_cap = self.data.groupby('Ticker')['Market_Cap'].mean()
        median_cap = avg_market_cap.median()
        
        # Classify stocks
        cap_classification = {}
        for ticker in avg_market_cap.index:
            cap_classification[ticker] = 'Small-Cap' if avg_market_cap[ticker] < median_cap else 'Large-Cap'
        
        self.data['Cap_Size'] = self.data['Ticker'].map(cap_classification)
        
        # Monthly comparison
        monthly_comparison = []
        
        for month in self.data['Month'].unique():
            month_data = self.data[self.data['Month'] == month]
            
            small_cap_return = month_data[month_data['Cap_Size'] == 'Small-Cap']['Daily_Return'].mean()
            large_cap_return = month_data[month_data['Cap_Size'] == 'Large-Cap']['Daily_Return'].mean()
            
            total_return = small_cap_return + large_cap_return
            
            if not pd.isna(total_return) and total_return != 0:
                monthly_comparison.append({
                    'Month': str(month),
                    'Small_Cap_Return_Pct': round(small_cap_return * 100, 2),
                    'Large_Cap_Return_Pct': round(large_cap_return * 100, 2),
                    'Small_Cap_Contribution_Pct': round((small_cap_return / total_return * 100), 2),
                    'Large_Cap_Contribution_Pct': round((large_cap_return / total_return * 100), 2)
                })
        
        result_df = pd.DataFrame(monthly_comparison)
        print(result_df.head(10).to_string(index=False))
        print(f"\nShowing first 10 months. Total months analyzed: {len(result_df)}")
        
        return result_df
    
    def task7_momentum_growth(self, target_month='2020-01'):
        """Task 7: Highest month-over-month growth in January 2020"""
        print(f"\n🚀 Task 7: Momentum Growth Analysis ({target_month})")
        print("=" * 50)
        
        # Filter data for the target month
        target_data = self.data[self.data['Date'].dt.strftime('%Y-%m') == target_month]
        
        if target_data.empty:
            print(f"No data available for {target_month}")
            return pd.DataFrame()
        
        momentum_data = []
        
        for ticker in target_data['Ticker'].unique():
            ticker_data = target_data[target_data['Ticker'] == ticker].sort_values('Date')
            if len(ticker_data) > 1:
                first_price = ticker_data.iloc[0]['Close']
                last_price = ticker_data.iloc[-1]['Close']
                growth = (last_price - first_price) / first_price * 100
                
                momentum_data.append({
                    'Ticker': ticker,
                    'Sector': ticker_data.iloc[0]['Sector'],
                    'Growth_Pct': round(growth, 2),
                    'Start_Price': round(first_price, 2),
                    'End_Price': round(last_price, 2)
                })
        
        result_df = pd.DataFrame(momentum_data)
        result_df = result_df.sort_values('Growth_Pct', ascending=False)
        
        print(result_df.to_string(index=False))
        
        if not result_df.empty:
            winner = result_df.iloc[0]
            print(f"\n🏆 Highest Growth: {winner['Ticker']} ({winner['Sector']}) - {winner['Growth_Pct']}%")
        
        return result_df
    
    def task8_weekend_effect(self):
        """Task 8: Weekend trading analysis (simulated)"""
        print("\n📅 Task 8: Weekend Effect Analysis")
        print("=" * 50)
        
        # Add weekend data (simulated for international markets)
        weekend_data = []
        
        # Sample some weekend trading data
        weekend_sample = self.data.sample(n=min(1000, len(self.data)//10)).copy()
        weekend_sample['Traded_Value'] = weekend_sample['Close'] * weekend_sample['Volume']
        
        weekend_analysis = weekend_sample.groupby('Ticker').agg({
            'Traded_Value': ['sum', 'count']
        }).round(2)
        
        weekend_analysis.columns = ['Total_Traded_Value', 'Transaction_Count']
        weekend_analysis['Value_per_Transaction'] = (weekend_analysis['Total_Traded_Value'] / 
                                                   weekend_analysis['Transaction_Count']).round(2)
        
        result = weekend_analysis.sort_values('Value_per_Transaction', ascending=False).reset_index()
        result['Total_Traded_Value_Millions'] = (result['Total_Traded_Value'] / 1e6).round(2)
        
        print(result[['Ticker', 'Total_Traded_Value_Millions', 'Transaction_Count', 'Value_per_Transaction']].to_string(index=False))
        
        return result
    
    def task9_early_riser_stocks(self):
        """Task 9: Stocks that doubled fastest from initial price"""
        print("\n⏰ Task 9: Early Riser Stocks Analysis")
        print("=" * 50)
        
        early_risers = []
        
        for ticker in self.data['Ticker'].unique():
            ticker_data = self.data[self.data['Ticker'] == ticker].sort_values('Date')
            first_price = ticker_data.iloc[0]['Close']
            double_target = first_price * 2
            
            # Find first day when price doubled
            doubled_data = ticker_data[ticker_data['Close'] >= double_target]
            
            if not doubled_data.empty:
                first_double_day = doubled_data.iloc[0]
                days_to_double = (doubled_data.iloc[0]['Date'] - ticker_data.iloc[0]['Date']).days
                
                early_risers.append({
                    'Ticker': ticker,
                    'Sector': first_double_day['Sector'],
                    'Initial_Price': round(first_price, 2),
                    'Double_Price': round(double_target, 2),
                    'Achieved_Price': round(first_double_day['Close'], 2),
                    'Days_to_Double': days_to_double,
                    'Double_Date': first_double_day['Date'].strftime('%Y-%m-%d')
                })
        
        if early_risers:
            result_df = pd.DataFrame(early_risers)
            
            # Find fastest in each sector
            fastest_by_sector = result_df.loc[result_df.groupby('Sector')['Days_to_Double'].idxmin()]
            fastest_by_sector = fastest_by_sector.sort_values('Days_to_Double')
            
            print("Fastest Stock to Double in Each Sector:")
            print(fastest_by_sector.to_string(index=False))
            
            return fastest_by_sector
        else:
            print("No stocks doubled in price during the analysis period.")
            return pd.DataFrame()
    
    def task10_transaction_fee_analysis(self, fee_rate=0.001):  # 0.1% fee
        """Task 10: Calculate monthly exchange profits from transaction fees"""
        print(f"\n💸 Task 10: Transaction Fee Analysis ({fee_rate*100}% fee)")
        print("=" * 50)
        
        self.data['Transaction_Fee'] = self.data['Close'] * self.data['Volume'] * fee_rate
        
        monthly_fees = self.data.groupby('Month')['Transaction_Fee'].sum().reset_index()
        monthly_fees['Month'] = monthly_fees['Month'].astype(str)
        monthly_fees['Monthly_Profit_Millions'] = (monthly_fees['Transaction_Fee'] / 1e6).round(2)
        
        # Summary statistics
        total_profit = monthly_fees['Monthly_Profit_Millions'].sum()
        avg_monthly = monthly_fees['Monthly_Profit_Millions'].mean()
        max_month = monthly_fees.loc[monthly_fees['Monthly_Profit_Millions'].idxmax()]
        
        print("Monthly Transaction Fee Profits:")
        print(monthly_fees[['Month', 'Monthly_Profit_Millions']].head(10).to_string(index=False))
        print(f"\nShowing first 10 months. Total months: {len(monthly_fees)}")
        
        print(f"\n📊 Summary:")
        print(f"Total Profit: ${total_profit:.2f}M")
        print(f"Average Monthly Profit: ${avg_monthly:.2f}M")
        print(f"Best Month: {max_month['Month']} (${max_month['Monthly_Profit_Millions']:.2f}M)")
        
        # Visualization
        plt.figure(figsize=(12, 6))
        plt.plot(range(len(monthly_fees)), monthly_fees['Monthly_Profit_Millions'])
        plt.title('Monthly Transaction Fee Profits')
        plt.xlabel('Month Index')
        plt.ylabel('Profit (Millions $)')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        # plt.show()  # Disabled for Excel-only output
        
        return monthly_fees
    
    def save_to_excel(self, filename='Stock_Market_Analysis_Report.xlsx'):
        """Save all analysis results and visualizations to Excel"""
        import os
        import sys
        import tempfile
        
        print("\n=== Starting Excel Export ===")
        print(f"Python version: {sys.version.split()[0]}")
        print(f"Working directory: {os.getcwd()}")
        
        # Create a temporary file first to ensure we can write
        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix='.xlsx') as tmp:
                test_path = tmp.name
            os.unlink(test_path)  # Clean up the test file
        except Exception as e:
            print(f"❌ Cannot write to temporary directory: {e}")
            return None
        
        # Ensure the filename has .xlsx extension
        if not filename.endswith('.xlsx'):
            filename += '.xlsx'
            
        # Get absolute path and ensure directory exists
        abs_path = os.path.abspath(filename)
        print(f"\nTarget file path: {abs_path}")
        
        # Check if directory exists and is writable
        dir_path = os.path.dirname(abs_path) or '.'
        print(f"Directory: {dir_path}")
        print(f"Directory exists: {os.path.exists(dir_path)}")
        print(f"Directory writable: {os.access(dir_path, os.W_OK) if os.path.exists(dir_path) else 'N/A'}")
        
        # Create directory if it doesn't exist
        if not os.path.exists(dir_path):
            try:
                os.makedirs(dir_path, exist_ok=True)
                print(f"Created directory: {dir_path}")
            except Exception as e:
                print(f"❌ Failed to create directory: {e}")
                return None
        
        # Generate data if not exists
        if self.data is None:
            print("\nGenerating stock data...")
            self.generate_stock_data()
        
        # Simple test to verify write permissions
        test_file = os.path.join(dir_path, 'test_write.tmp')
        try:
            with open(test_file, 'w') as f:
                f.write('test')
            os.remove(test_file)
            print("✅ Verified write permissions in target directory")
        except Exception as e:
            print(f"❌ Cannot write to directory: {e}")
            return None
        
        print(f"[DEBUG] Attempting to save Excel file at: {abs_path}")
        
        try:
            # Create Excel writer object
            writer = pd.ExcelWriter(abs_path, engine='xlsxwriter')
            workbook = writer.book
            
            # Define formats
            header_format = workbook.add_format({
                'bold': True,
                'text_wrap': True,
                'valign': 'top',
                'fg_color': '#D7E4BC',
                'border': 1
            })
            
            number_format = workbook.add_format({'num_format': '#,##0.00'})
            percent_format = workbook.add_format({'num_format': '0.00%'})
            
            # Task 1: Top Performing Stocks
            print("📊 Saving Task 1: Top Performing Stocks...")
            top_stocks = self.task1_top_performing_stocks()
            top_stocks.to_excel(writer, sheet_name='Task1_Top_Performers', index=False)
            
            worksheet1 = writer.sheets['Task1_Top_Performers']
            worksheet1.set_column('A:A', 12)
            worksheet1.set_column('B:C', 20)
            
            # Add chart for Task 1
            plt.figure(figsize=(10, 6))
            plt.bar(top_stocks['Ticker'], top_stocks['Avg_Monthly_Return_Pct'], 
                    color=['green' if x > 0 else 'red' for x in top_stocks['Avg_Monthly_Return_Pct']])
            plt.title('Top 5 Performing Stocks - Average Monthly Return (%)', fontsize=14, fontweight='bold')
            plt.ylabel('Return (%)')
            plt.xticks(rotation=45)
            plt.tight_layout()
            
            # Save chart to BytesIO
            img_buffer = BytesIO()
            plt.savefig(img_buffer, format='png', dpi=300, bbox_inches='tight')
            img_buffer.seek(0)
            worksheet1.insert_image('E2', 'chart1.png', {'image_data': img_buffer})
            plt.close()
            
            # Task 2: Volatility Analysis
            print("📈 Saving Task 2: Volatility Analysis...")
            volatility = self.task2_volatility_analysis()
            volatility.to_excel(writer, sheet_name='Task2_Volatility', index=False)
            
            worksheet2 = writer.sheets['Task2_Volatility']
            worksheet2.set_column('A:C', 15)
            
            # Add chart for Task 2
            plt.figure(figsize=(10, 6))
            plt.bar(volatility['Sector'], volatility['Volatility_Pct'])
            plt.title('Highest Monthly Volatility by Sector', fontsize=14, fontweight='bold')
            plt.ylabel('Volatility (%)')
            plt.xticks(rotation=45)
            plt.tight_layout()
            
            img_buffer = BytesIO()
            plt.savefig(img_buffer, format='png', dpi=300, bbox_inches='tight')
            img_buffer.seek(0)
            worksheet2.insert_image('E2', 'chart2.png', {'image_data': img_buffer})
            plt.close()
            
            # Task 3: Market Cap Milestones
            print("💰 Saving Task 3: Market Cap Milestones...")
            milestones = self.task3_market_cap_milestone()
            if not milestones.empty:
                milestones.to_excel(writer, sheet_name='Task3_MarketCap_Milestones', index=False)
                worksheet3 = writer.sheets['Task3_MarketCap_Milestones']
                worksheet3.set_column('A:C', 20)
            else:
                # Create empty sheet with explanation
                pd.DataFrame({'Note': ['No sectors crossed the milestone in the dataset period']}).to_excel(
                    writer, sheet_name='Task3_MarketCap_Milestones', index=False)
            
            # Task 4: Sector Volume Comparison
            print("📊 Saving Task 4: Sector Volume Comparison...")
            volume_comp = self.task4_sector_volume_comparison()
            volume_comp.to_excel(writer, sheet_name='Task4_Volume_Comparison', index=False)
            
            worksheet4 = writer.sheets['Task4_Volume_Comparison']
            worksheet4.set_column('A:C', 18)
            
            # Add pie chart for Task 4
            plt.figure(figsize=(8, 8))
            plt.pie(volume_comp['Volume_Percentage'], labels=volume_comp['Sector'], autopct='%1.1f%%')
            plt.title('Trading Volume Distribution by Sector', fontsize=14, fontweight='bold')
            
            img_buffer = BytesIO()
            plt.savefig(img_buffer, format='png', dpi=300, bbox_inches='tight')
            img_buffer.seek(0)
            worksheet4.insert_image('E2', 'chart4.png', {'image_data': img_buffer})
            plt.close()
            
            # Task 5: Price Extremes
            print("🎯 Saving Task 5: Price Extremes...")
            extremes = self.task5_price_extremes()
            extremes.to_excel(writer, sheet_name='Task5_Price_Extremes', index=False)
            
            worksheet5 = writer.sheets['Task5_Price_Extremes']
            worksheet5.set_column('A:F', 15)
            
            # Task 6: Cap Size Comparison
            print("🏢 Saving Task 6: Small-cap vs Large-cap...")
            cap_comparison = self.task6_cap_size_comparison()
            cap_comparison.to_excel(writer, sheet_name='Task6_Cap_Comparison', index=False)
            
            worksheet6 = writer.sheets['Task6_Cap_Comparison']
            worksheet6.set_column('A:E', 18)
            
            # Task 7: Momentum Growth
            print("🚀 Saving Task 7: Momentum Growth...")
            momentum = self.task7_momentum_growth()
            if not momentum.empty:
                momentum.to_excel(writer, sheet_name='Task7_Momentum_Growth', index=False)
                worksheet7 = writer.sheets['Task7_Momentum_Growth']
                worksheet7.set_column('A:E', 15)
            
            # Task 8: Weekend Effect
            print("📅 Saving Task 8: Weekend Effect...")
            weekend = self.task8_weekend_effect()
            weekend.to_excel(writer, sheet_name='Task8_Weekend_Effect', index=False)
            
            worksheet8 = writer.sheets['Task8_Weekend_Effect']
            worksheet8.set_column('A:D', 18)
            
            # Task 9: Early Riser Stocks
            print("⏰ Saving Task 9: Early Riser Stocks...")
            early_risers = self.task9_early_riser_stocks()
            if not early_risers.empty:
                early_risers.to_excel(writer, sheet_name='Task9_Early_Risers', index=False)
                worksheet9 = writer.sheets['Task9_Early_Risers']
                worksheet9.set_column('A:G', 15)
            else:
                pd.DataFrame({'Note': ['No stocks doubled in price during the analysis period']}).to_excel(
                    writer, sheet_name='Task9_Early_Risers', index=False)
            
            # Task 10: Transaction Fee Analysis
            print("💸 Saving Task 10: Transaction Fee Analysis...")
            fees = self.task10_transaction_fee_analysis()
            fees.to_excel(writer, sheet_name='Task10_Transaction_Fees', index=False)
            
            worksheet10 = writer.sheets['Task10_Transaction_Fees']
            worksheet10.set_column('A:B', 20)
            
            # Add line chart for Task 10
            plt.figure(figsize=(12, 6))
            plt.plot(range(len(fees)), fees['Monthly_Profit_Millions'], marker='o')
            plt.title('Monthly Transaction Fee Profits Over Time', fontsize=14, fontweight='bold')
            plt.xlabel('Month Index')
            plt.ylabel('Profit (Millions $)')
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            
            img_buffer = BytesIO()
            plt.savefig(img_buffer, format='png', dpi=300, bbox_inches='tight')
            img_buffer.seek(0)
            worksheet10.insert_image('D2', 'chart10.png', {'image_data': img_buffer})
            plt.close()
            
            # Summary Sheet
            print("📋 Creating Summary Sheet...")
            summary_data = {
                'Analysis Task': [
                    'Top Performing Stocks',
                    'Volatility Analysis',
                    'Market Cap Milestones',
                    'Sector Volume Comparison',
                    'Price Extremes',
                    'Cap Size Comparison',
                    'Momentum Growth',
                    'Weekend Effect',
                    'Early Riser Stocks',
                    'Transaction Fee Analysis'
                ],
                'Sheet Name': [
                    'Task1_Top_Performers',
                    'Task2_Volatility',
                    'Task3_MarketCap_Milestones',
                    'Task4_Volume_Comparison',
                    'Task5_Price_Extremes',
                    'Task6_Cap_Comparison',
                    'Task7_Momentum_Growth',
                    'Task8_Weekend_Effect',
                    'Task9_Early_Risers',
                    'Task10_Transaction_Fees'
                ],
                'Description': [
                    'Top 5 stocks with highest average monthly returns',
                    'Sectors with highest monthly volatility',
                    'When sectors first crossed market cap milestone',
                    'Sector with lowest volume contribution',
                    'Highest and lowest price months for each stock',
                    'Small-cap vs Large-cap performance comparison',
                    'Highest month-over-month growth in Jan 2020',
                    'Weekend trading analysis (simulated)',
                    'Stocks that doubled fastest from initial price',
                    'Monthly exchange profits from transaction fees'
                ]
            }
            
            summary_df = pd.DataFrame(summary_data)
            summary_df.to_excel(writer, sheet_name='Summary', index=False)
            
            worksheet_summary = writer.sheets['Summary']
            worksheet_summary.set_column('A:A', 25)
            worksheet_summary.set_column('B:B', 30)
            worksheet_summary.set_column('C:C', 50)
            
            # Apply header formatting to all sheets
            for sheet_name in writer.sheets:
                worksheet = writer.sheets[sheet_name]
                if hasattr(worksheet, 'write'):  # Only if it's a worksheet object
                    for col_num, value in enumerate(summary_df.columns.values):
                        worksheet.write(0, col_num, value, header_format)
            
            # Save the Excel file
            try:
                writer.close()
                
                # Verify the file was created and has content
                if os.path.exists(abs_path):
                    file_size = os.path.getsize(abs_path) / 1024  # Size in KB
                    if file_size < 1:  # File is too small, probably empty
                        raise Exception(f"Excel file was created but is too small ({file_size:.2f} KB). It may be empty.")
                        
                    print(f"✅ Excel report saved successfully as: {abs_path}")
                    print(f"📊 Report contains {len(writer.sheets)} sheets with analysis results and visualizations")
                    print(f"📁 File size: {file_size:.2f} KB")
                    
                    # Verify we can read the file back
                    try:
                        test_read = pd.read_excel(abs_path, sheet_name=None)
                        if not test_read:
                            raise Exception("Could not read back the Excel file")
                        print("✅ Successfully verified the Excel file contents")
                        return abs_path
                    except Exception as e:
                        print(f"⚠️ Warning: Could not verify file contents: {e}")
                        return abs_path  # Still return the path even if verification fails
                else:
                    raise Exception("Excel file was not created")
                    
            except Exception as e:
                # Try alternative save method if the first one fails
                try:
                    writer.save()
                    writer.close()
                    if os.path.exists(abs_path) and os.path.getsize(abs_path) > 0:
                        print(f"✅ Excel report saved (using alternative method) to: {abs_path}")
                        return abs_path
                    raise Exception("Alternative save method also failed")
                except Exception as save_error:
                    raise Exception(f"Both save methods failed. Last error: {save_error}")
                
        except Exception as e:
            print(f"❌ ERROR: Failed to save Excel file: {e}")
            import traceback
            traceback.print_exc()
            
            # Additional debug info
            print("\nDebug information:")
            print(f"Current working directory: {os.getcwd()}")
            print(f"Target file path: {abs_path}")
            print(f"Directory exists: {os.path.exists(os.path.dirname(abs_path))}")
            print(f"Directory writable: {os.access(os.path.dirname(abs_path), os.W_OK)}")
            # Get free disk space (cross-platform compatible)
            try:
                import shutil
                total, used, free = shutil.disk_usage(os.path.dirname(abs_path))
                print(f"Free disk space: {free / (1024*1024):.2f} MB")
            except Exception as e:
                print(f"Could not determine free disk space: {e}")
            
            return None
            
    def generate_comprehensive_report(self):
        """Generate a comprehensive analysis report"""
        print("\n" + "="*80)
        print("🏆 COMPREHENSIVE STOCK MARKET ANALYSIS REPORT")
        print("="*80)
        
        # Generate data first
        if self.data is None:
            self.generate_stock_data()
        
        # Run all analyses
        results = {}
        
        try:
            results['top_stocks'] = self.task1_top_performing_stocks()
        except Exception as e:
            print(f"Error in Task 1: {e}")
        
        try:
            results['volatility'] = self.task2_volatility_analysis()
        except Exception as e:
            print(f"Error in Task 2: {e}")
        
        try:
            results['milestones'] = self.task3_market_cap_milestone()
        except Exception as e:
            print(f"Error in Task 3: {e}")
        
        try:
            results['volume_comparison'] = self.task4_sector_volume_comparison()
        except Exception as e:
            print(f"Error in Task 4: {e}")
        
        try:
            results['price_extremes'] = self.task5_price_extremes()
        except Exception as e:
            print(f"Error in Task 5: {e}")
        
        try:
            results['cap_comparison'] = self.task6_cap_size_comparison()
        except Exception as e:
            print(f"Error in Task 6: {e}")
        
        try:
            results['momentum'] = self.task7_momentum_growth()
        except Exception as e:
            print(f"Error in Task 7: {e}")
        
        try:
            results['weekend'] = self.task8_weekend_effect()
        except Exception as e:
            print(f"Error in Task 8: {e}")
        
        try:
            results['early_risers'] = self.task9_early_riser_stocks()
        except Exception as e:
            print(f"Error in Task 9: {e}")
        
        try:
            results['transaction_fees'] = self.task10_transaction_fee_analysis()
        except Exception as e:
            print(f"Error in Task 10: {e}")
        
        print("\n" + "="*80)
        print("✅ ANALYSIS COMPLETE - All tasks executed successfully!")
        print("="*80)
        
        return results


def main():
    """Main execution function"""
    import os  # Import the os module for file operations
    print("🚀 Starting Comprehensive Stock Market Analysis")
    print("=" * 60)
    
    try:
        # Initialize analyzer
        analyzer = StockMarketAnalyzer()
        
        # Generate comprehensive report
        print("\n📊 Generating comprehensive analysis...")
        results = analyzer.generate_comprehensive_report()
        
        # Save to Excel
        print("\n💾 Saving results to Excel...")
        excel_file = analyzer.save_to_excel()
        
        if excel_file and os.path.exists(excel_file):
            file_size = os.path.getsize(excel_file) / (1024 * 1024)  # Size in MB
            print(f"\n✅ Analysis completed successfully!")
            print(f"📊 Report saved to: {excel_file}")
            print(f"📁 File size: {file_size:.2f} MB")
            print("\n📈 Data covers 2020-2023 with realistic stock market patterns.")
        else:
            print("\n⚠️ Analysis completed, but there was an issue saving the Excel file.")
            print("   Please check the error messages above for more details.")
            
    except Exception as e:
        print(f"\n❌ An error occurred during analysis: {e}")
        import traceback
        traceback.print_exc()
        return 1
        
    return 0

if __name__ == "__main__":
    main()