# # import pandas as pd


# # def configure_pandas_display() -> None:
# #     """Configure pandas display options."""
# #     pd.set_option('display.max_rows', None)
# #     pd.set_option('display.max_columns', None)
# #     pd.set_option('display.width', None)


# # def read_excel_base_sheet(file_path: str) -> pd.DataFrame:
# #     """Read the Base sheet (first sheet) with proper headers."""
# #     df = pd.read_excel(
# #         file_path,
# #         sheet_name=0,
# #         skiprows=2,
# #         keep_default_na=False,
# #         na_values=['']
# #     )
# #     return df


# # def get_unique_values(df: pd.DataFrame) -> tuple:
# #     """Get unique values from Practice, Region, and Month columns."""

# #     practices = df['Practice'].astype(str).replace('', pd.NA).dropna().unique().tolist()
# #     regions = df['Region'].astype(str).replace('', pd.NA).dropna().unique().tolist()
# #     months = df['Month'].astype(str).replace('', pd.NA).dropna().unique().tolist()

# #     practices = [p for p in practices if p.lower() != 'nan' and p != '']
# #     regions = [r for r in regions if r.lower() != 'nan' and r != '']
# #     months = [m for m in months if m.lower() != 'nan' and m != '']

# #     return practices, regions, months


# # def display_data_info(df: pd.DataFrame) -> None:
# #     """Display information about loaded data."""

# #     print("\n┌" + "─" * 68 + "┐")
# #     print("│  DATA INFORMATION:" + " " * 49 + "│")
# #     print("├" + "─" * 68 + "┤")
# #     print(f"│    Total Rows Loaded    : {len(df):<40} │")
# #     print(f"│    Total Columns        : {len(df.columns):<40} │")
# #     print("└" + "─" * 68 + "┘")


# # def get_user_selection(practices: list, regions: list, months: list) -> tuple:
# #     """Get user selection for Practice, Region, and Month."""

# #     print("\n" + "=" * 70)
# #     print(" " * 20 + "AVAILABLE OPTIONS")
# #     print("=" * 70)

# #     # Practice
# #     print("\n┌" + "─" * 68 + "┐")
# #     print("│  PRACTICE (Column P)" + " " * 47 + "│")
# #     print("├" + "─" * 68 + "┤")
# #     for i, practice in enumerate(practices, 1):
# #         print(f"│    {i}. {str(practice)[:58]:<60} │")
# #     print("└" + "─" * 68 + "┘")

# #     while True:
# #         try:
# #             practice_idx = int(input("\n>> Select PRACTICE (enter number): ")) - 1
# #             if 0 <= practice_idx < len(practices):
# #                 selected_practice = practices[practice_idx]
# #                 break
# #             print("✗ Invalid selection.")
# #         except ValueError:
# #             print("✗ Enter a valid number.")

# #     # Region
# #     print("\n┌" + "─" * 68 + "┐")
# #     print("│  REGION (Column S)" + " " * 49 + "│")
# #     print("├" + "─" * 68 + "┤")
# #     for i, region in enumerate(regions, 1):
# #         print(f"│    {i}. {str(region)[:58]:<60} │")
# #     print("└" + "─" * 68 + "┘")

# #     while True:
# #         try:
# #             region_idx = int(input("\n>> Select REGION (enter number): ")) - 1
# #             if 0 <= region_idx < len(regions):
# #                 selected_region = regions[region_idx]
# #                 break
# #             print("✗ Invalid selection.")
# #         except ValueError:
# #             print("✗ Enter a valid number.")

# #     # Month
# #     print("\n┌" + "─" * 68 + "┐")
# #     print("│  MONTH (Column T)" + " " * 50 + "│")
# #     print("├" + "─" * 68 + "┤")
# #     for i, month in enumerate(months, 1):
# #         print(f"│    {i}. {str(month)[:58]:<60} │")
# #     print("└" + "─" * 68 + "┘")

# #     while True:
# #         try:
# #             month_idx = int(input("\n>> Select MONTH (enter number): ")) - 1
# #             if 0 <= month_idx < len(months):
# #                 selected_month = months[month_idx]
# #                 break
# #             print("✗ Invalid selection.")
# #         except ValueError:
# #             print("✗ Enter a valid number.")

# #     return selected_practice, selected_region, selected_month


# # def calculate_net_revenue(df: pd.DataFrame, practice: str, region: str, month: str) -> float:
# #     """
# #     Calculate Total Net Revenue.
    
# #     SUMIFS Logic:
# #     - Sum Column K (Net REV)
# #     - Where Column P (Practice) = selected Practice
# #     - Where Column S (Region) = selected Region
# #     - Where Column T (Month) = selected Month
# #     - Divide by 1000
# #     """

# #     filtered = df[
# #         (df['Practice'].astype(str) == str(practice)) &
# #         (df['Region'].astype(str) == str(region)) &
# #         (df['Month'].astype(str) == str(month))
# #     ]

# #     net_revenue = pd.to_numeric(filtered['Net REV'], errors='coerce').fillna(0).sum() / 1000
# #     return net_revenue


# # def calculate_cogs(df: pd.DataFrame, practice: str, region: str, month: str) -> tuple:
# #     """
# #     Calculate COGS w/o Overhead for Billable and Bench separately.
    
# #     SUMIFS Logic:
# #     - Sum Column L (COGS w/o Overhead)
# #     - Where Column P (Practice) = selected Practice
# #     - Where Column S (Region) = selected Region
# #     - Where Column T (Month) = selected Month
# #     - Where Column R (Billable / Bench) = 'Billable' or 'Bench'
# #     - Divide by 1000
    
# #     Returns:
# #     - cogs_billable: COGS for Billable type
# #     - cogs_bench: COGS for Bench type
# #     """

# #     # Filter by Practice, Region, and Month
# #     filtered = df[
# #         (df['Practice'].astype(str) == str(practice)) &
# #         (df['Region'].astype(str) == str(region)) &
# #         (df['Month'].astype(str) == str(month))
# #     ]

# #     # COGS - Billable
# #     billable_df = filtered[filtered['Billable / Bench'].astype(str) == 'Billable']
# #     cogs_billable = pd.to_numeric(billable_df['COGS w/o Overhead'], errors='coerce').fillna(0).sum() / 1000

# #     # COGS - Bench
# #     bench_df = filtered[filtered['Billable / Bench'].astype(str) == 'Bench']
# #     cogs_bench = pd.to_numeric(bench_df['COGS w/o Overhead'], errors='coerce').fillna(0).sum() / 1000

# #     return cogs_billable, cogs_bench


# # def calculate_delivery_overhead(df: pd.DataFrame, practice: str, region: str, month: str) -> float:
# #     """
# #     Calculate Delivery Overhead (POH).
    
# #     SUMIFS Logic:
# #     - Sum Column N (POH)
# #     - Where Column P (Practice) = selected Practice
# #     - Where Column S (Region) = selected Region
# #     - Where Column T (Month) = selected Month
# #     - Divide by 1000
    
# #     Returns:
# #     - delivery_overhead: Total POH in thousands
# #     """

# #     # Filter by Practice, Region, and Month
# #     filtered = df[
# #         (df['Practice'].astype(str) == str(practice)) &
# #         (df['Region'].astype(str) == str(region)) &
# #         (df['Month'].astype(str) == str(month))
# #     ]

# #     # Sum POH column and divide by 1000
# #     delivery_overhead = pd.to_numeric(filtered['POH'], errors='coerce').fillna(0).sum() / 1000

# #     return delivery_overhead


# # def format_number(value) -> str:
# #     """Format number: negative in (), zero as -, else normal."""
# #     if pd.isna(value) or value == 0:
# #         return " -   "
# #     elif value < 0:
# #         return f" {abs(value):,.2f}"
# #     return f" {value:,.2f} "


# # def display_result(practice: str, region: str, month: str, 
# #                    net_revenue: float, cogs_billable: float, cogs_bench: float,
# #                    delivery_overhead: float) -> None:
# #     """Display the calculated results."""
    
# #     print("\n" + "=" * 70)
# #     print(" " * 28 + "RESULT")
# #     print("=" * 70)

# #     # Selected Filters
# #     print("\n┌" + "─" * 68 + "┐")
# #     print("│  SELECTED FILTERS:" + " " * 49 + "│")
# #     print("├" + "─" * 68 + "┤")
# #     print(f"│    Practice (Column P) : {str(practice)[:40]:<40}  │")
# #     print(f"│    Region   (Column S) : {str(region)[:40]:<40}  │")
# #     print(f"│    Month    (Column T) : {str(month)[:40]:<40}  │")
# #     print("└" + "─" * 68 + "┘")

# #     # Output Values
# #     print("\n┌" + "─" * 68 + "┐")
# #     print("│  OUTPUT VALUES (in thousands):" + " " * 36 + " │")
# #     print("├" + "─" * 68 + "┤")
# #     print(f"│    Net Revenue (Column K)                        : {format_number(net_revenue):>12}    │")
# #     print("├" + "─" * 68 + "┤")
# #     print(f"│    COGS Billable (Column L, R='Billable')        : {format_number(cogs_billable):>12}    │")
# #     print(f"│    COGS Bench    (Column L, R='Bench')           : {format_number(cogs_bench):>12}    │")
# #     total_cogs = cogs_billable + cogs_bench
# #     print(f"│    TOTAL COGS                                    : {format_number(total_cogs):>12}    │")
# #     print("├" + "─" * 68 + "┤")
# #     #percentage of COGS
# #     print(f"│    COGS Billable % (Column L, R='Billable')      : {format_number(cogs_billable/net_revenue *100):>12}    │")
# #     print(f"│    COGS Bench %   (Column L, R='Bench')          : {format_number(cogs_bench/net_revenue *100):>12}    │")
# #     print(f"│    COGS  %                                       : {format_number(total_cogs/net_revenue*100):>12}    │")
# #     print("├" + "─" * 68 + "┤")
# #     #end

# #     #gross profit
# #     gross_profit = net_revenue-total_cogs
# #     print(f"│    Gross Profit                                   : {format_number(gross_profit):>12}   │")
# #     print(f"│    Gross Profit %                                 : {format_number((gross_profit) *100):>12}   │")
# #     print("├" + "─" * 68 + "┤")
# #     #end

# #     print(f"│    Delivery Overhead (Column N - POH)            : {format_number(delivery_overhead):>12}    │")
# #     print("└" + "─" * 68 + "┘")

# #     #Delivery margin
# #     delivery_margin = gross_profit - delivery_overhead
# #     print(f"│   Delivery margin                                 : {format_number(delivery_margin):>12}   │")
# #     print(f"│   Delivery margin %                               : {format_number((delivery_margin/net_revenue) *100):>12}   │")
# #     print("├" + "─" * 68 + "┤")
# #     #end
# #     print("\n" + "=" * 70)


# # def main():
# #     """Main execution function."""
    
# #     print("\n" + "=" * 70)
# #     print(" " * 20 + "FINANCE REPORT TOOL")
# #     print("=" * 70)
    
# #     file_path = "/home/yaashwin/finance_project/Template - for Automation.xlsx"

# #     while True:
# #         try:
# #             configure_pandas_display()
# #             df = read_excel_base_sheet(file_path)

# #             practices, regions, months = get_unique_values(df)

# #             # Get user selection
# #             p, r, m = get_user_selection(practices, regions, months)
            
# #             # Calculate Net Revenue
# #             net_rev = calculate_net_revenue(df, p, r, m)
            
# #             # Calculate COGS (Billable and Bench)
# #             cogs_billable, cogs_bench = calculate_cogs(df, p, r, m)
            
# #             # Calculate Delivery Overhead
# #             delivery_overhead = calculate_delivery_overhead(df, p, r, m)

# #             # Display Results
# #             display_result(p, r, m, net_rev, cogs_billable, cogs_bench, delivery_overhead)

# #             # Continue or Exit
# #             choice = input("\nDo you want to continue? (Y/N): ").strip().lower()
# #             if choice != 'y':
# #                 print("\n👋 Exiting Finance Report Tool. Goodbye!")
# #                 break

# #         except Exception as e:
# #             print(f"✗ Error: {e}")
# #             import traceback
# #             traceback.print_exc()


# # if __name__ == "__main__":
# #     main()
# import pandas as pd


# def configure_pandas_display() -> None:
#     """Configure pandas display options."""
#     pd.set_option('display.max_rows', None)
#     pd.set_option('display.max_columns', None)
#     pd.set_option('display.width', None)


# def read_excel_base_sheet(file_path: str) -> pd.DataFrame:
#     """Read the Base sheet (first sheet) with proper headers."""
#     df = pd.read_excel(
#         file_path,
#         sheet_name=0,
#         skiprows=2,
#         keep_default_na=False,
#         na_values=['']
#     )
#     return df


# def get_unique_values(df: pd.DataFrame) -> tuple:
#     """Get unique values from Practice and Region columns."""

#     practices = df['Practice'].astype(str).replace('', pd.NA).dropna().unique().tolist()
#     regions = df['Region'].astype(str).replace('', pd.NA).dropna().unique().tolist()

#     practices = [p for p in practices if p.lower() != 'nan' and p != '']
#     regions = [r for r in regions if r.lower() != 'nan' and r != '']

#     return practices, regions


# def get_user_selection(practices: list, regions: list) -> tuple:
#     """Get user selection for Practice and Region only."""

#     print("\n" + "=" * 70)
#     print(" " * 20 + "AVAILABLE OPTIONS")
#     print("=" * 70)

#     # Practice
#     print("\n┌" + "─" * 68 + "┐")
#     print("│  PRACTICE (Column P)" + " " * 47 + "│")
#     print("├" + "─" * 68 + "┤")
#     for i, practice in enumerate(practices, 1):
#         print(f"│    {i}. {str(practice)[:58]:<60} │")
#     print("└" + "─" * 68 + "┘")

#     while True:
#         try:
#             practice_idx = int(input("\n>> Select PRACTICE (enter number): ")) - 1
#             if 0 <= practice_idx < len(practices):
#                 selected_practice = practices[practice_idx]
#                 break
#             print("✗ Invalid selection.")
#         except ValueError:
#             print("✗ Enter a valid number.")

#     # Region
#     print("\n┌" + "─" * 68 + "┐")
#     print("│  REGION (Column S)" + " " * 49 + "│")
#     print("├" + "─" * 68 + "┤")
#     for i, region in enumerate(regions, 1):
#         print(f"│    {i}. {str(region)[:58]:<60} │")
#     print("└" + "─" * 68 + "┘")

#     while True:
#         try:
#             region_idx = int(input("\n>> Select REGION (enter number): ")) - 1
#             if 0 <= region_idx < len(regions):
#                 selected_region = regions[region_idx]
#                 break
#             print("✗ Invalid selection.")
#         except ValueError:
#             print("✗ Enter a valid number.")

#     return selected_practice, selected_region


# def calculate_net_revenue(df: pd.DataFrame, practice: str, region: str, month: str) -> float:
#     """Calculate Total Net Revenue for a specific month."""

#     filtered = df[
#         (df['Practice'].astype(str) == str(practice)) &
#         (df['Region'].astype(str) == str(region)) &
#         (df['Month'].astype(str) == str(month))
#     ]

#     net_revenue = pd.to_numeric(filtered['Net REV'], errors='coerce').fillna(0).sum() / 1000
#     return net_revenue


# def calculate_cogs(df: pd.DataFrame, practice: str, region: str, month: str) -> tuple:
#     """Calculate COGS w/o Overhead for Billable and Bench separately for a specific month."""

#     filtered = df[
#         (df['Practice'].astype(str) == str(practice)) &
#         (df['Region'].astype(str) == str(region)) &
#         (df['Month'].astype(str) == str(month))
#     ]

#     # COGS - Billable
#     billable_df = filtered[filtered['Billable / Bench'].astype(str) == 'Billable']
#     cogs_billable = pd.to_numeric(billable_df['COGS w/o Overhead'], errors='coerce').fillna(0).sum() / 1000

#     # COGS - Bench
#     bench_df = filtered[filtered['Billable / Bench'].astype(str) == 'Bench']
#     cogs_bench = pd.to_numeric(bench_df['COGS w/o Overhead'], errors='coerce').fillna(0).sum() / 1000

#     return cogs_billable, cogs_bench


# def calculate_delivery_overhead(df: pd.DataFrame, practice: str, region: str, month: str) -> float:
#     """Calculate Delivery Overhead (POH) for a specific month."""

#     filtered = df[
#         (df['Practice'].astype(str) == str(practice)) &
#         (df['Region'].astype(str) == str(region)) &
#         (df['Month'].astype(str) == str(month))
#     ]

#     delivery_overhead = pd.to_numeric(filtered['POH'], errors='coerce').fillna(0).sum() / 1000
#     return delivery_overhead


# def calculate_all_months(df: pd.DataFrame, practice: str, region: str) -> dict:
#     """Calculate all metrics for all 12 months."""
    
#     months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
#     results = {
#         'Net Revenue': {},
#         'COGS Billable': {},
#         'COGS Bench': {},
#         'Total COGS': {},
#         'COGS Billable %': {},
#         'COGS Bench %': {},
#         'Total COGS %': {},
#         'Gross Profit': {},
#         'Gross Profit %': {},
#         'Delivery Overhead': {},
#         'Delivery Overhead %': {},
#         'Delivery Margin': {},
#         'Delivery Margin %': {}
#     }
    
#     for month in months:
#         # Net Revenue
#         net_rev = calculate_net_revenue(df, practice, region, month)
#         results['Net Revenue'][month] = net_rev
        
#         # COGS
#         cogs_billable, cogs_bench = calculate_cogs(df, practice, region, month)
#         results['COGS Billable'][month] = cogs_billable
#         results['COGS Bench'][month] = cogs_bench
#         total_cogs = cogs_billable + cogs_bench
#         results['Total COGS'][month] = total_cogs
        
#         # COGS Percentages
#         if net_rev != 0:
#             results['COGS Billable %'][month] = (cogs_billable / net_rev) * 100
#             results['COGS Bench %'][month] = (cogs_bench / net_rev) * 100
#             results['Total COGS %'][month] = (total_cogs / net_rev) * 100
#         else:
#             results['COGS Billable %'][month] = 0
#             results['COGS Bench %'][month] = 0
#             results['Total COGS %'][month] = 0
        
#         # Gross Profit
#         gross_profit = net_rev - total_cogs
#         results['Gross Profit'][month] = gross_profit
#         if net_rev != 0:
#             results['Gross Profit %'][month] = (gross_profit / net_rev) * 100
#         else:
#             results['Gross Profit %'][month] = 0
        
#         # Delivery Overhead
#         delivery_overhead = calculate_delivery_overhead(df, practice, region, month)
#         results['Delivery Overhead'][month] = delivery_overhead
#         if net_rev != 0:
#             results['Delivery Overhead %'][month] = (delivery_overhead / net_rev) * 100
#         else:
#             results['Delivery Overhead %'][month] = 0
        
#         # Delivery Margin
#         delivery_margin = gross_profit - delivery_overhead
#         results['Delivery Margin'][month] = delivery_margin
#         if net_rev != 0:
#             results['Delivery Margin %'][month] = (delivery_margin / net_rev) * 100
#         else:
#             results['Delivery Margin %'][month] = 0
    
#     # Calculate YTD (Year to Date)
#     ytd_net_rev = sum(results['Net Revenue'].values())
#     ytd_cogs_billable = sum(results['COGS Billable'].values())
#     ytd_cogs_bench = sum(results['COGS Bench'].values())
#     ytd_total_cogs = sum(results['Total COGS'].values())
#     ytd_gross_profit = sum(results['Gross Profit'].values())
#     ytd_delivery_overhead = sum(results['Delivery Overhead'].values())
#     ytd_delivery_margin = sum(results['Delivery Margin'].values())
    
#     results['Net Revenue']['YTD'] = ytd_net_rev
#     results['COGS Billable']['YTD'] = ytd_cogs_billable
#     results['COGS Bench']['YTD'] = ytd_cogs_bench
#     results['Total COGS']['YTD'] = ytd_total_cogs
#     results['Gross Profit']['YTD'] = ytd_gross_profit
#     results['Delivery Overhead']['YTD'] = ytd_delivery_overhead
#     results['Delivery Margin']['YTD'] = ytd_delivery_margin
    
#     # YTD Percentages
#     if ytd_net_rev != 0:
#         results['COGS Billable %']['YTD'] = (ytd_cogs_billable / ytd_net_rev) * 100
#         results['COGS Bench %']['YTD'] = (ytd_cogs_bench / ytd_net_rev) * 100
#         results['Total COGS %']['YTD'] = (ytd_total_cogs / ytd_net_rev) * 100
#         results['Gross Profit %']['YTD'] = (ytd_gross_profit / ytd_net_rev) * 100
#         results['Delivery Overhead %']['YTD'] = (ytd_delivery_overhead / ytd_net_rev) * 100
#         results['Delivery Margin %']['YTD'] = (ytd_delivery_margin / ytd_net_rev) * 100
#     else:
#         results['COGS Billable %']['YTD'] = 0
#         results['COGS Bench %']['YTD'] = 0
#         results['Total COGS %']['YTD'] = 0
#         results['Gross Profit %']['YTD'] = 0
#         results['Delivery Overhead %']['YTD'] = 0
#         results['Delivery Margin %']['YTD'] = 0
    
#     return results


# def format_number(value) -> str:
#     """Format number: negative in (), zero as -, else normal."""
#     if pd.isna(value) or value == 0:
#         return "-"
#     elif value < 0:
#         return f"({abs(value):,.2f})"
#     return f"{value:,.2f}"


# def format_percent(value) -> str:
#     """Format percentage: zero as -, else with % sign."""
#     if pd.isna(value) or value == 0:
#         return "-"
#     elif value < 0:
#         return f"({abs(value):,.1f}%)"
#     return f"{value:,.1f}%"


# def display_result(practice: str, region: str, results: dict) -> None:
#     """Display the calculated results in monthly table format."""
    
#     months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec', 'YTD']
    
#     print("\n" + "=" * 160)
#     print(" " * 70 + "RESULT")
#     print("=" * 160)

#     # Selected Filters
#     print(f"\n  Practice : {practice}")
#     print(f"  Region   : {region}")
#     print()

#     # Header
#     header = f"{'Metric':<22}|"
#     for month in months:
#         header += f"{month:^11}|"
#     print(header)
#     print("-" * 160)

#     # Metrics to display with their format type
#     metrics = [
#         ('Net Revenue', 'number'),
#         ('COGS Billable', 'number'),
#         ('COGS Bench', 'number'),
#         ('Total COGS', 'number'),
#         ('COGS Billable %', 'percent'),
#         ('COGS Bench %', 'percent'),
#         ('Total COGS %', 'percent'),
#         ('Gross Profit', 'number'),
#         ('Gross Profit %', 'percent'),
#         ('Delivery Overhead', 'number'),
#         ('Delivery Overhead %', 'percent'),
#         ('Delivery Margin', 'number'),
#         ('Delivery Margin %', 'percent')
#     ]

#     for metric, fmt_type in metrics:
#         row = f"{metric:<22}|"
#         for month in months:
#             value = results[metric][month]
#             if fmt_type == 'percent':
#                 formatted = format_percent(value)
#             else:
#                 formatted = format_number(value)
#             row += f"{formatted:^11}|"
#         print(row)
        
#         # Add separator after certain metrics
#         if metric in ['Net Revenue', 'Total COGS', 'Total COGS %', 'Gross Profit %', 'Delivery Overhead %']:
#             print("-" * 160)

#     print("=" * 160)


# def main():
#     """Main execution function."""
    
#     print("\n" + "=" * 70)
#     print(" " * 20 + "FINANCE REPORT TOOL")
#     print("=" * 70)
    
#     file_path = "/home/yaashwin/finance_project/Template - for Automation.xlsx"

#     while True:
#         try:
#             configure_pandas_display()
#             df = read_excel_base_sheet(file_path)

#             practices, regions = get_unique_values(df)

#             # Get user selection (Practice and Region only - no month)
#             p, r = get_user_selection(practices, regions)
            
#             # Calculate all metrics for all 12 months
#             results = calculate_all_months(df, p, r)

#             # Display Results
#             display_result(p, r, results)

#             # Continue or Exit
#             choice = input("\nDo you want to continue? (Y/N): ").strip().lower()
#             if choice != 'y':
#                 print("\n👋 Exiting Finance Report Tool. Goodbye!")
#                 break

#         except Exception as e:
#             print(f"✗ Error: {e}")
#             import traceback
#             traceback.print_exc()


# if __name__ == "__main__":
#     main()
import pandas as pd
from itertools import product


def configure_pandas_display() -> None:
    """Configure pandas display options."""
    pd.set_option('display.max_rows', None)
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', None)


def read_excel_base_sheet(file_path: str) -> pd.DataFrame:
    """Read the Base sheet (first sheet) with proper headers."""
    df = pd.read_excel(
        file_path,
        sheet_name=0,
        skiprows=2,
        keep_default_na=False,
        na_values=['']
    )
    return df


def get_unique_values(df: pd.DataFrame) -> tuple:
    """Get unique values from Practice and Region columns."""

    practices = df['Practice'].astype(str).replace('', pd.NA).dropna().unique().tolist()
    regions = df['Region'].astype(str).replace('', pd.NA).dropna().unique().tolist()

    practices = [p for p in practices if p.lower() != 'nan' and p != '']
    regions = [r for r in regions if r.lower() != 'nan' and r != '']

    return practices, regions


def get_mode_selection() -> str:
    """Get user selection for mode: Selective or Collective."""
    
    print("\n┌" + "─" * 68 + "┐")
    print("│  SELECT MODE" + " " * 55 + "│")
    print("├" + "─" * 68 + "┤")
    print("│    1. Selective  - Choose specific Practice and Region            │")
    print("│    2. Collective - Separate output for ALL Practice-Region combos │")
    print("└" + "─" * 68 + "┘")

    while True:
        try:
            mode_idx = int(input("\n>> Select MODE (enter number): "))
            if mode_idx == 1:
                return 'selective'
            elif mode_idx == 2:
                return 'collective'
            print("✗ Invalid selection. Please enter 1 or 2.")
        except ValueError:
            print("✗ Enter a valid number.")


def get_user_selection(practices: list, regions: list) -> tuple:
    """Get user selection for Practice and Region only."""

    print("\n" + "=" * 70)
    print(" " * 20 + "AVAILABLE OPTIONS")
    print("=" * 70)

    # Practice
    print("\n┌" + "─" * 68 + "┐")
    print("│  PRACTICE (Column P)" + " " * 47 + "│")
    print("├" + "─" * 68 + "┤")
    for i, practice in enumerate(practices, 1):
        print(f"│    {i}. {str(practice)[:58]:<60} │")
    print("└" + "─" * 68 + "┘")

    while True:
        try:
            practice_idx = int(input("\n>> Select PRACTICE (enter number): ")) - 1
            if 0 <= practice_idx < len(practices):
                selected_practice = practices[practice_idx]
                break
            print("✗ Invalid selection.")
        except ValueError:
            print("✗ Enter a valid number.")

    # Region
    print("\n┌" + "─" * 68 + "┐")
    print("│  REGION (Column S)" + " " * 49 + "│")
    print("├" + "─" * 68 + "┤")
    for i, region in enumerate(regions, 1):
        print(f"│    {i}. {str(region)[:58]:<60} │")
    print("└" + "─" * 68 + "┘")

    while True:
        try:
            region_idx = int(input("\n>> Select REGION (enter number): ")) - 1
            if 0 <= region_idx < len(regions):
                selected_region = regions[region_idx]
                break
            print("✗ Invalid selection.")
        except ValueError:
            print("✗ Enter a valid number.")

    return selected_practice, selected_region


def calculate_net_revenue(df: pd.DataFrame, practice: str, region: str, month: str) -> float:
    """Calculate Total Net Revenue for a specific month."""

    filtered = df[
        (df['Practice'].astype(str) == str(practice)) &
        (df['Region'].astype(str) == str(region)) &
        (df['Month'].astype(str) == str(month))
    ]

    net_revenue = pd.to_numeric(filtered['Net REV'], errors='coerce').fillna(0).sum() / 1000
    return net_revenue


def calculate_cogs(df: pd.DataFrame, practice: str, region: str, month: str) -> tuple:
    """Calculate COGS w/o Overhead for Billable and Bench separately for a specific month."""

    filtered = df[
        (df['Practice'].astype(str) == str(practice)) &
        (df['Region'].astype(str) == str(region)) &
        (df['Month'].astype(str) == str(month))
    ]

    # COGS - Billable
    billable_df = filtered[filtered['Billable / Bench'].astype(str) == 'Billable']
    cogs_billable = pd.to_numeric(billable_df['COGS w/o Overhead'], errors='coerce').fillna(0).sum() / 1000

    # COGS - Bench
    bench_df = filtered[filtered['Billable / Bench'].astype(str) == 'Bench']
    cogs_bench = pd.to_numeric(bench_df['COGS w/o Overhead'], errors='coerce').fillna(0).sum() / 1000

    return cogs_billable, cogs_bench


def calculate_delivery_overhead(df: pd.DataFrame, practice: str, region: str, month: str) -> float:
    """Calculate Delivery Overhead (POH) for a specific month."""

    filtered = df[
        (df['Practice'].astype(str) == str(practice)) &
        (df['Region'].astype(str) == str(region)) &
        (df['Month'].astype(str) == str(month))
    ]

    delivery_overhead = pd.to_numeric(filtered['POH'], errors='coerce').fillna(0).sum() / 1000
    return delivery_overhead


def calculate_all_months(df: pd.DataFrame, practice: str, region: str) -> dict:
    """Calculate all metrics for all 12 months."""
    
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    results = {
        'Net Revenue': {},
        'COGS Billable': {},
        'COGS Bench': {},
        'Total COGS': {},
        'COGS Billable %': {},
        'COGS Bench %': {},
        'Total COGS %': {},
        'Gross Profit': {},
        'Gross Profit %': {},
        'Delivery Overhead': {},
        'Delivery Overhead %': {},
        'Delivery Margin': {},
        'Delivery Margin %': {}
    }
    
    for month in months:
        # Net Revenue
        net_rev = calculate_net_revenue(df, practice, region, month)
        results['Net Revenue'][month] = net_rev
        
        # COGS
        cogs_billable, cogs_bench = calculate_cogs(df, practice, region, month)
        results['COGS Billable'][month] = cogs_billable
        results['COGS Bench'][month] = cogs_bench
        total_cogs = cogs_billable + cogs_bench
        results['Total COGS'][month] = total_cogs
        
        # COGS Percentages
        if net_rev != 0:
            results['COGS Billable %'][month] = (cogs_billable / net_rev) * 100
            results['COGS Bench %'][month] = (cogs_bench / net_rev) * 100
            results['Total COGS %'][month] = (total_cogs / net_rev) * 100
        else:
            results['COGS Billable %'][month] = 0
            results['COGS Bench %'][month] = 0
            results['Total COGS %'][month] = 0
        
        # Gross Profit
        gross_profit = net_rev - total_cogs
        results['Gross Profit'][month] = gross_profit
        if net_rev != 0:
            results['Gross Profit %'][month] = (gross_profit / net_rev) * 100
        else:
            results['Gross Profit %'][month] = 0
        
        # Delivery Overhead
        delivery_overhead = calculate_delivery_overhead(df, practice, region, month)
        results['Delivery Overhead'][month] = delivery_overhead
        if net_rev != 0:
            results['Delivery Overhead %'][month] = (delivery_overhead / net_rev) * 100
        else:
            results['Delivery Overhead %'][month] = 0
        
        # Delivery Margin
        delivery_margin = gross_profit - delivery_overhead
        results['Delivery Margin'][month] = delivery_margin
        if net_rev != 0:
            results['Delivery Margin %'][month] = (delivery_margin / net_rev) * 100
        else:
            results['Delivery Margin %'][month] = 0
    
    # Calculate YTD (Year to Date)
    ytd_net_rev = sum(results['Net Revenue'].values())
    ytd_cogs_billable = sum(results['COGS Billable'].values())
    ytd_cogs_bench = sum(results['COGS Bench'].values())
    ytd_total_cogs = sum(results['Total COGS'].values())
    ytd_gross_profit = sum(results['Gross Profit'].values())
    ytd_delivery_overhead = sum(results['Delivery Overhead'].values())
    ytd_delivery_margin = sum(results['Delivery Margin'].values())
    
    results['Net Revenue']['YTD'] = ytd_net_rev
    results['COGS Billable']['YTD'] = ytd_cogs_billable
    results['COGS Bench']['YTD'] = ytd_cogs_bench
    results['Total COGS']['YTD'] = ytd_total_cogs
    results['Gross Profit']['YTD'] = ytd_gross_profit
    results['Delivery Overhead']['YTD'] = ytd_delivery_overhead
    results['Delivery Margin']['YTD'] = ytd_delivery_margin
    
    # YTD Percentages
    if ytd_net_rev != 0:
        results['COGS Billable %']['YTD'] = (ytd_cogs_billable / ytd_net_rev) * 100
        results['COGS Bench %']['YTD'] = (ytd_cogs_bench / ytd_net_rev) * 100
        results['Total COGS %']['YTD'] = (ytd_total_cogs / ytd_net_rev) * 100
        results['Gross Profit %']['YTD'] = (ytd_gross_profit / ytd_net_rev) * 100
        results['Delivery Overhead %']['YTD'] = (ytd_delivery_overhead / ytd_net_rev) * 100
        results['Delivery Margin %']['YTD'] = (ytd_delivery_margin / ytd_net_rev) * 100
    else:
        results['COGS Billable %']['YTD'] = 0
        results['COGS Bench %']['YTD'] = 0
        results['Total COGS %']['YTD'] = 0
        results['Gross Profit %']['YTD'] = 0
        results['Delivery Overhead %']['YTD'] = 0
        results['Delivery Margin %']['YTD'] = 0
    
    return results


def format_number(value) -> str:
    """Format number: negative in (), zero as -, else normal."""
    if pd.isna(value) or value == 0:
        return "-"
    elif value < 0:
        return f"({abs(value):,.2f})"
    return f"{value:,.2f}"


def format_percent(value) -> str:
    """Format percentage: zero as -, else with % sign."""
    if pd.isna(value) or value == 0:
        return "-"
    elif value < 0:
        return f"({abs(value):,.1f}%)"
    return f"{value:,.1f}%"


def display_result(practice: str, region: str, results: dict, combo_number: int = None, total_combos: int = None) -> None:
    """Display the calculated results in monthly table format."""
    
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec', 'YTD']
    
    print("\n" + "=" * 160)
    if combo_number and total_combos:
        print(f" " * 60 + f"RESULT [{combo_number}/{total_combos}]")
    else:
        print(" " * 70 + "RESULT")
    print("=" * 160)

    # Selected Filters
    print(f"\n  Practice : {practice}")
    print(f"  Region   : {region}")
    print()

    # Header
    header = f"{'Metric':<22}|"
    for month in months:
        header += f"{month:^11}|"
    print(header)
    print("-" * 160)

    # Metrics to display with their format type
    metrics = [
        ('Net Revenue', 'number'),
        ('COGS Billable', 'number'),
        ('COGS Bench', 'number'),
        ('Total COGS', 'number'),
        ('COGS Billable %', 'percent'),
        ('COGS Bench %', 'percent'),
        ('Total COGS %', 'percent'),
        ('Gross Profit', 'number'),
        ('Gross Profit %', 'percent'),
        ('Delivery Overhead', 'number'),
        ('Delivery Overhead %', 'percent'),
        ('Delivery Margin', 'number'),
        ('Delivery Margin %', 'percent')
    ]

    for metric, fmt_type in metrics:
        row = f"{metric:<22}|"
        for month in months:
            value = results[metric][month]
            if fmt_type == 'percent':
                formatted = format_percent(value)
            else:
                formatted = format_number(value)
            row += f"{formatted:^11}|"
        print(row)
        
        # Add separator after certain metrics
        if metric in ['Net Revenue', 'Total COGS', 'Total COGS %', 'Gross Profit %', 'Delivery Overhead %']:
            print("-" * 160)

    print("=" * 160)


def run_collective_mode(df: pd.DataFrame, practices: list, regions: list) -> None:
    """Run collective mode - generate output for all Practice-Region combinations."""
    
    # Generate all combinations
    combinations = list(product(practices, regions))
    total_combos = len(combinations)
    
    # Generate report for each combination directly
    for i, (practice, region) in enumerate(combinations, 1):
        # Calculate metrics
        results = calculate_all_months(df, practice, region)
        
        # Display results
        display_result(practice, region, results, combo_number=i, total_combos=total_combos)


def main():
    """Main execution function."""
    
    print("\n" + "=" * 70)
    print(" " * 20 + "FINANCE REPORT TOOL")
    print("=" * 70)
    
    file_path = "/home/yaashwin/finance_project/Template - for Automation.xlsx"

    while True:
        try:
            configure_pandas_display()
            df = read_excel_base_sheet(file_path)

            practices, regions = get_unique_values(df)

            # Get mode selection first (Selective or Collective)
            mode = get_mode_selection()
            
            if mode == 'selective':
                # Selective mode: User selects specific Practice and Region
                p, r = get_user_selection(practices, regions)
                
                # Calculate all metrics for all 12 months
                results = calculate_all_months(df, p, r)

                # Display Results
                display_result(p, r, results)
            
            else:
                # Collective mode: Generate separate output for ALL combinations directly
                run_collective_mode(df, practices, regions)

            # Continue or Exit
            choice = input("\nDo you want to continue? (Y/N): ").strip().lower()
            if choice != 'y':
                print("\n👋 Exiting Finance Report Tool. Goodbye!")
                break

        except Exception as e:
            print(f"✗ Error: {e}")
            import traceback
            traceback.print_exc()


if __name__ == "__main__":
    main()