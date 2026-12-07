import pandas as pd
import matplotlib.pyplot as plt

# Load the financial statement dataset
file_path = "C:\\Users\\sales\\OneDrive\\Desktop\\UK Financial Market Project\\archive\\Financial_Statements.csv"
df = pd.read_csv(file_path)

print(df.head())

#Understand the shape 
print("Dataset shape:")
print(df.shape)

#Examine the columns
print("\nColumn names:")
print(df.columns)

#Check Datatype
print("\nData types")
print(df.dtypes)

#Checking missing values
print("\nMissing values:")
print(df.isnull().sum())


#Check exact duplicate rows
print("\nNumber of duplicated rows:")
print(df.duplicated().sum())

#eXAMINE BASIC STATISTICS

print("\nSummary statistics:")
print(df.describe())

#DATA-QUALITY INVESTIGATION

company_year_counts =(
    df.groupby(["Company", "Year"])
    .size()
    .reset_index(name="Record_Count")
)

print("\nRepeated company-year combinations:")
print(
    company_year_counts[
        company_year_counts["Record_Count"] > 1
    ]
)

#Net profit greater than revenue

unusual_profit= df[df["Net_Profit"] > df["Revenue"]]

print("\nRecords where Net Profit is greater than Revenue:")
print(unusual_profit)

print("\nNumber of these records:")
print(len(unusual_profit))

#Check for negative and zero values

print("\nNegative Revenue:")
print((df["Revenue"] < 0).sum())

print("\nNegative Net Profit:")
print((df["Net_Profit"] < 0).sum())

print("\nNegative Total Assets:")
print((df["Total_Assets"] < 0).sum())

print("\nZero Revenue:")
print((df["Revenue"] == 0).sum())

print("\nZero Total Assets:")
print((df["Total_Assets"] == 0).sum())



print(type(df))


#Aggregate financial values by company and year

annual_financials = (
    df.groupby(["Company", "Year"], as_index=False)
    .agg(
        Revenue=("Revenue", "sum"),
        Net_Profit=("Net_Profit", "sum"),
        Total_Assets=("Total_Assets", "mean"),
        Record_Count=("Company", "size")
    )
)

print("\nAggregated annual financial data:")
print(annual_financials.head(10))

print("\nAggregated dataset shape:")
print(annual_financials.shape)



#Calcualte financial rations

annual_financials["Profit_Margin"] = (
    annual_financials["Net_Profit"]
    / annual_financials["Revenue"]
    *100
).round(2)


annual_financials["ROA"] = (
    annual_financials["Net_Profit"]
    / annual_financials["Total_Assets"]
    * 100
).round(2)

print("\nAnnual financial metrics:")
print(annual_financials.head(10))

#Calculate Net Profit Margin

annual_financials["Profit_Margin"] = (
    annual_financials["Net_Profit"]
    / annual_financials["Revenue"]
    *100

).round(2)


#Calculate Return on Assets

annual_financials["ROA"] = (
    annual_financials["Net_Profit"]
    / annual_financials["Total_Assets"]
    *100
).round(2)


#Display the first 10 results
print("\nAnnual financial metrics:")
print(
    annual_financials[[
        "Company",
        "Year",
        "Revenue",
        "Net_Profit",
        "Total_Assets",
        "Record_Count",
        "Profit_Margin",
        "ROA"
    ]].head(10)
)

#Check unusually high profit margins

high_margin = annual_financials[
    annual_financials["Profit_Margin"] > 100
]

print("\ncompany-year groups with Ptofit Margin above 100%:")
print(high_margin)

print("\nNumber of groups with Profit Margin above 100%:")
print(len(high_margin))


#Save the clean analyticaldataset
annual_financials.to_csv(
    "annual_financials_clean.csv",
    index=False
)

print("\nClean annual financial dataset saved successfully.")

#STAGE 4: EXPLORATOTRY FINANCIAL ANALYSIS

#Calculate the total revenue by company

revenue_by_company =(
    annual_financials.groupby("Company", as_index=False)
    .agg(Total_Revenue=("Revenue",  "sum"))
    .sort_values("Total_Revenue", ascending=False)

)

print("\nTotal revenue by company:")
print(revenue_by_company)


#Display the top five companies

top_5_revenue= revenue_by_company.head(5)

print("\nTop 5 companies by total revenue:")
print(top_5_revenue)

#Make the value easier to read

top_5_revenue = top_5_revenue.copy()

top_5_revenue["Total_Revenue_Billions"] = (
    top_5_revenue["Total_Revenue"] / 1_000_000_000
).round(2)

print("\nTop 5 companies by total revenue in billions:")
print(
    top_5_revenue[
        ["Company", "Total_Revenue_Billions"]
    ]
)

#Add a validation check

print("\nNumber of companies analysed:")
print(revenue_by_company["Company"].nunique())

print("\nTotal revenue represente in the analysis:")
print(revenue_by_company["Total_Revenue"].sum())


#Calculate total net profit by company

profit_by_company = (
    annual_financials.groupby("Company", as_index=False)
    .agg(Total_Net_Profit=("Net_Profit", "sum"))
    .sort_values("Total_Net_Profit", ascending=False)

)

print("\nTotal net profit by company:")
print(profit_by_company)

#Select the top 5 companies

top_5_profit = profit_by_company.head(5).copy()

#Convert the value into billions

top_5_profit["Total_Net_Profit_Billions"] =  (
    top_5_profit["Total_Net_Profit"] / 1_000_000_000
).round(2)

#ADD A PROFITABLE COMPARISION

#Combine company revenue and profit results

company_performance = revenue_by_company.merge(
    profit_by_company,
    on="Company"
)

#Calculate overall profit margin for each company

company_performance["Overall_Profit_MArgin"] = (
    company_performance["Total_Net_Profit"]
    / company_performance["Total_Revenue"]
).round(2)


#Sort by total net profit

company_performance = company_performance.sort_values(
    "Total_Net_Profit",
    ascending=False
)

#Combine total revenue and total net profit

company_performance = revenue_by_company.merge(
    profit_by_company, on="Company"
)

#Calcualte Overall Profit Margin

company_performance["Overall_Profit_Margin"] = (
    company_performance["Total_Net_Profit"]
    / company_performance["Total_Revenue"]
    *100
).round(2)

#Check columns

print("\nColumns in company_performance:")
print(company_performance.columns.tolist())

#Rank the companies by profit marging


profit_margin_ranking = company_performance.sort_values(
    "Overall_Profit_Margin",
    ascending=False
)

print("\nTop 5 companies by overall profit margin:")
print(
    profit_margin_ranking[
    [
    "Company",
    "Total_Revenue",
    "Total_Net_Profit",
    "Overall_Profit_Margin"
    ]
].head(5)
)


#Calculate average ROA by company

roa_by_company = (
    annual_financials.groupby("Company", as_index=False)
    .agg(Average_ROA=("ROA", "mean"))
)

#Round to two decimal places

roa_by_company["Average_ROA"] = (
    roa_by_company["Average_ROA"].round(2)
)

print("\nAverage ROA by company:")
print(roa_by_company)


#Rank companies by average ROA

roa_ranking = roa_by_company.sort_values(
    "Average_ROA",
    ascending=False
)


print("\nTop 5 companies by average ROA:")
print(roa_ranking.head(5))


#Calculate total financial performance by year

performance_by_year = (
    annual_financials.groupby("Year", as_index=False)
    .agg(
        Total_Revenue=("Revenue", "sum"),
        Total_Net_Profit=("Net_Profit", "sum")
    )
    .sort_values("Year")
)

print("\nFinancial performance by year:")
print(performance_by_year)


#Convert values into Billions for readability

performance_by_year["Revenue_Billions"] = (
    performance_by_year["Total_Revenue"] / 1_000_000_000
).round(2)

performance_by_year["Net_Profit_Billions"] = (
    performance_by_year["Total_Net_Profit"] / 1_000_000_000
).round(2)


print("\nAnnual revenue and net profit in billions:")
print(
    performance_by_year[
        ["Year",
         "Revenue_Billions",
         "Net_Profit_Billions"]
    ]
)

#Calculate annual overall profit margin

performance_by_year["Annual_Profit_Margin"] = (
    performance_by_year["Total_Net_Profit"]
    / performance_by_year["Total_Revenue"]
    * 100
).round(2)

print("\nAnnual financial performance:")
print(
    performance_by_year[
        [
            "Year",
            "Revenue_Billions",
            "Net_Profit_Billions",
            "Annual_Profit_Margin"
        ]
    ]
)

#Count source records represented in each yearr

records_by_year = (
    annual_financials.groupby("Year",  as_index=False)
    .agg(Source_Record_Count=("Record_Count", "sum"))
)

performance_by_year = performance_by_year.merge(
    records_by_year,
    on="Year"
)

print("\nAnnual performance with source-record counts:")
print(
    performance_by_year[
        [
            "Year",
            "Source_Record_Count",
            "Revenue_Billions",
            "Net_Profit_Billions",
            "Annual_Profit_Margin"

        ]
    ]
)


#Calculate yer-on-year percentage changes

performance_by_year["Revenue_YoY_Change"] = (
    performance_by_year["Total_Revenue"]
    .pct_change()
    .mul(100)
    .round(2)
)

performance_by_year["Net_Profit_YoY_Change"] = (
    performance_by_year["Total_Net_Profit"]
    .pct_change()
    .mul(100)
    .round(2)
)

print("\nYear_on_year financial changes:")
print(
    performance_by_year[
        [
            "Year",
            "Revenue_Billions",
            "Revenue_YoY_Change",
            "Net_Profit_Billions",
            "Net_Profit_YoY_Change",
            "Annual_Profit_Margin"
        ]
    ]
)


#IDENTIFY THE STRONGEST AND WEAKEST CHANGES

#Identify strongest and weakest revenue growth

best_revenue_growth = performance_by_year.loc[
    performance_by_year["Revenue_YoY_Change"].idxmax()
]

weakest_revenue_growth = performance_by_year.loc[
    performance_by_year["Revenue_YoY_Change"].idxmin()
]

#Identify strongest and weakest net-profit growth

best_profit_growth = performance_by_year.loc[
    performance_by_year["Net_Profit_YoY_Change"].idxmax()
]


weakest_profit_growth = performance_by_year.loc[
    performance_by_year["Net_Profit_YoY_Change"].idxmin()
]

print("\nStrongest revenue growth:")
print(
    best_revenue_growth[
        ["Year", "Revenue_YoY_Change"]
    ]
)


print("\nWeakest revenue growth:")
print(
    weakest_revenue_growth[
        ["Year", "Revenue_YoY_Change"]
    ]
)


print("\nStrongest net-profit growth:")
print(
    best_profit_growth[
        [
            "Year", "Net_Profit_YoY_Change"
        ]
    ]
)


print("\nWeakest net-profit growth:")
print(
    weakest_profit_growth[
        ["Year", "Net_Profit_YoY_Change"]
    ]
)


# VISUALISATION 1: TOP 5 COMPANIES BY TOTAL REVENUE

# Sort the top five companies from lowest to highest
# so the largest bar appears at the top

top_5_revenue_chart = top_5_revenue.sort_values(
    "Total_Revenue_Billions",
    ascending=True
)

# Create the chart

plt.figure(figsize=(10, 6))

plt.barh(
    top_5_revenue_chart["Company"],
    top_5_revenue_chart["Total_Revenue_Billions"],
    color="steelblue"
)

# Add chart title and labels

plt.title(
    "Top 5 Companies by Total Revenue",
    fontsize=14,
    fontweight="bold"
)

plt.xlabel("Total Revenue (Billions)")
plt.ylabel("Company")


# Add value labels to the bars

for index, value in enumerate(
    top_5_revenue_chart["Total_Revenue_Billions"]
):
    plt.text(
        value + 0.1,
        index,
        f"{value:.2f}",
        va="center"
    )


# Improve the layout

plt.tight_layout()


# Save the chart

plt.savefig(
    "top_5_companies_by_revenue.png",
    dpi=300,
    bbox_inches="tight"
)


# Display the chart

plt.show()