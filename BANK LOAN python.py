import pandas as pd
df = pd.read_csv(r"D:\downloads\financial_loan.csv")
print(df)


import pandas as pd

# Ensure issue_date is datetime with day-first format
df['issue_date'] = pd.to_datetime(df['issue_date'], dayfirst=True)

latest_issue_date = df['issue_date'].max()
latest_year = latest_issue_date.year
latest_month = latest_issue_date.month

# Filter for latest month
mtd_data = df[
    (df['issue_date'].dt.year == latest_year) &
    (df['issue_date'].dt.month == latest_month)
]

# Count unique loan applications
mtd_loan_application = mtd_data['id'].nunique()

print(
    f"MTD loan application (for {latest_issue_date.strftime('%B %Y')}): "
    f"{mtd_loan_application}"
)







total_funded_amount = df['loan_amount'].sum()
total_funded_amount_millions = total_funded_amount / 1_000_000

print("the total funded amount: ${:.3f}M".format(total_funded_amount_millions))

import pandas as pd

# Ensure issue_date is datetime with day-first format
df['issue_date'] = pd.to_datetime(df['issue_date'], dayfirst=True)

latest_issue_date = df['issue_date'].max()
latest_year = latest_issue_date.year
latest_month = latest_issue_date.month

# Filter for latest month
mtd_data = df[
    (df['issue_date'].dt.year == latest_year) &
    (df['issue_date'].dt.month == latest_month)
]

# Calculate MTD total funded amount
mtd_total_funded_amount = mtd_data['loan_amount'].sum()
mtd_total_funded_amount_millions = mtd_total_funded_amount / 1_000_000

print(
    f"MTD total funded amount (for {latest_issue_date.strftime('%B %Y')}): "
    f"${mtd_total_funded_amount_millions:.3f}M"
)



## INTEREST RATE
avg_interest_rate = df['int_rate'].mean()*100
print("the avg int rate :{:.2f}%".format(avg_interest_rate))





import pandas as pd
df = pd.read_csv(r"D:\downloads\financial_loan.csv")
print(df)

## AVG INTEREST RATE
avg_interest_rate = df['int_rate'].mean()*100
print("the avg int rate :{:.2f}%".format(avg_interest_rate))

## AVG DTI(DEBT - TO - INCOME)RATIO
avg_dti_rate = df['dti'].mean()*100
print("the avg int rate :{:.2f}%".format(avg_dti_rate))



##Good Loan Metrice
good_loan = df[df['loan_status'].isin(['Fully Paid','Current'])]

total_loan_application = df['id'].count()
good_loan_application = good_loan['id'].count()
good_loan_funded_amount = good_loan['loan_amount'].sum()
good_loan_received_amount = good_loan['total_payment'].sum()

good_loan_funded_amount_millions = good_loan_funded_amount / 1_000_000
good_loan_received_amount_millions = good_loan_received_amount / 1_000_000

good_loan_percentage = good_loan_application / total_loan_application * 100

print("good_loan_application:", good_loan_application)
print("good_loan_funded_amount : ${:.3f}M".format(good_loan_funded_amount_millions))
print("good_loan_received_amount : ${:.3f}M".format(good_loan_received_amount_millions))
print("good_loan_percentage : {:.2f}%".format(good_loan_percentage))



### BAD LOAN METRICE
bad_loan = df[df['loan_status'].isin(['Charged Off'])]

total_loan_application = df['id'].count()
bad_loan_application = bad_loan['id'].count()
bad_loan_funded_amount = bad_loan['loan_amount'].sum()
bad_loan_received_amount = bad_loan['total_payment'].sum()

bad_loan_funded_amount_millions = bad_loan_funded_amount / 1_000_000
bad_loan_received_amount_millions = bad_loan_received_amount / 1_000_000

bad_loan_percentage = bad_loan_application / total_loan_application * 100

print("bad_loan_application:", bad_loan_application)
print("bad_loan_funded_amount : ${:.3f}M".format(bad_loan_funded_amount_millions))
print("bad_loan_received_amount : ${:.3f}M".format(bad_loan_received_amount_millions))
print("bad_loan_percentage : {:.2f}%".format(bad_loan_percentage))




import pandas as pd
import matplotlib.pyplot as plt

# Ensure issue_date is datetime
df['issue_date'] = pd.to_datetime(df['issue_date'], dayfirst=True, errors='coerce')
df = df.dropna(subset=['issue_date'])  # drop rows where conversion failed

# Group by Year-Month and sum total_payment
monthly_received = (
    df.groupby(df['issue_date'].dt.to_period('M'))['total_payment']
      .sum()
      .div(1_000_000)  # convert to millions
      .reset_index(name='total_payment_millions')
)

# Convert period to string for plotting
monthly_received['month_name'] = monthly_received['issue_date'].astype(str)

# Plot
plt.figure(figsize=(12,6))
plt.fill_between(monthly_received['month_name'], monthly_received['total_payment_millions'],
                 color='lightgreen', alpha=0.5)
plt.plot(monthly_received['month_name'], monthly_received['total_payment_millions'],
         color='green', linewidth=2, marker='o')

# Add labels above points
for i, row in monthly_received.iterrows():
    plt.text(i, row['total_payment_millions'] + 0.1,
             f"{row['total_payment_millions']:.2f}",
             ha='center', va='bottom', fontsize=9, color='black')

plt.title("Monthly Trend of Total Amount Received", fontsize=14)
plt.xlabel("Month")
plt.ylabel("Total Amount Received (Millions)")
plt.xticks(ticks=range(len(monthly_received)), labels=monthly_received['month_name'], rotation=45)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()









