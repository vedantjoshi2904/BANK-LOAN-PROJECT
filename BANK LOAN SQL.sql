SELECT * FROM financial_risk.financial_loan2;
-- Total Application--
select count(id) as Total_Application from financial_risk.financial_loan
SELECT COUNT(id) AS MTR_Total_Application
FROM financial_risk.financial_loan
WHERE MONTH(STR_TO_DATE(issue_date, '%Y-%m-%d')) = 12;
SELECT COUNT(id) AS PMTD_Total_Application
FROM financial_risk.financial_loan
WHERE MONTH(STR_TO_DATE(issue_date, '%Y-%m-%d')) = 11;
-- Total Loan AMount--
select sum(loan_amount) as Total_Funded FROM financial_risk.financial_loan;
select sum(loan_amount) as MTR_Total_Application FROM financial_risk.financial_loan where MONTH(str_to_date(issue_date, '%Y-%m-%d')) = 12;
select sum(loan_amount) as SMTR_Total_Application FROM financial_risk.financial_loan where MONTH(str_to_date(issue_date, '%Y-%m-%d')) = 11;
-- Total Payment--
select sum(total_payment) as Total_Payment FROM financial_risk.financial_loan;
select sum(loan_amount) as MTR_Total_Payment FROM financial_risk.financial_loan where MONTH(str_to_date(issue_date, '%Y-%m-%d')) = 12;
select sum(loan_amount) as PMTR_Total_Payment FROM financial_risk.financial_loan where MONTH(str_to_date(issue_date, '%Y-%m-%d')) = 11;
-- Average Interest Rate--
select avg(int_rate)*100 as avg_int_rate from financial_risk.financial_loan2;
select avg(int_rate)*100 as PTR_avg_int_rate from financial_risk.financial_loan2 where month(str_to_date(issue_date, '%Y-%m-%d')) = 11;
select avg(int_rate)*100 as MTR_avg_int_rate from financial_risk.financial_loan2 where month(str_to_date(issue_date, '%Y-%m-%d')) = 12;
-- Average DTI --
select avg(dti)*100 as Avg_dti from financial_risk.financial_loan2;
select avg(dti)*100 as PTR_avg_dti_rate from financial_risk.financial_loan2 where month(str_to_date(issue_date, '%Y-%m-%d')) = 11;
select avg(dti)*100 as MTR_avg_dti_rate from financial_risk.financial_loan2 where month(str_to_date(issue_date, '%Y-%m-%d')) = 12;
-- Good Loan status --
select (count(case when loan_status = "Fully Paid" or loan_status = "Current" then id end) * 100.0) /count(id) as Good_percentage from financial_risk.financial_loan2;
select count(id) as Good_loan_Application 
from financial_risk.financial_loan2
where loan_status = "Fully Paid" or loan_status = "Current";
select sum(loan_amount) as Good_loan_amount 
from financial_risk.financial_loan2
where loan_status = "Fully Paid" or loan_status = "Current";
select sum(total_payment) as Good_payment_amount 
from financial_risk.financial_loan2
where loan_status = "Fully Paid" or loan_status = "Current";
-- Bad Loan Percenatge --
select count(case when loan_status = "Charged off" then id end) *100.00 / count(id) as Bad_loan_percentage 
from financial_risk.financial_loan2;
-- Bad Loan Application --
select count(id) as Bad_loan_application 
from financial_risk.financial_loan2
where loan_status = "Charged off";
-- Bad Loan Funded --
select sum(loan_amount) as Bad_loan_amount
from financial_risk.financial_loan2
where loan_status = "Charged off";
-- Bad loan Recivied --
select sum(total_payment) as Bad_loan_received 
from financial_risk.financial_loan2
where loan_status = "Charged off";
-- Loan Status --
select 
loan_status,
count(id) as Loancount,
sum(total_payment) as TotalPayment,
sum(loan_amount) as LoanAmount,
avg(int_rate * 100) as InterestRate,
avg(dti *100) as DTI
from financial_risk.financial_loan2
group by loan_status;
-- Status Mtd and Ptd--
SELECT
    loan_status,
    SUM(total_payment) AS MTD_total_payment,
    SUM(loan_amount) AS PTD_total_received
FROM financial_risk.financial_loan2
WHERE MONTH(STR_TO_DATE(issue_date, '%Y-%m-%d')) = 12
GROUP BY loan_status;
-- Month loan --
SELECT 
    MONTH(STR_TO_DATE(issue_date, '%M/%d/%Y')) AS Month_Number, 
    MONTHNAME(STR_TO_DATE(issue_date, '%M/%d/%Y')) AS Month_Name, 
    COUNT(id) AS Total_Loan_Applications,
    SUM(loan_amount) AS Total_Funded_Amount,
    SUM(total_payment) AS Total_Amount_Received
FROM  financial_risk.financial_loan2
GROUP BY MONTH(STR_TO_DATE(issue_date, '%m/%d/%Y')), MONTHNAME(STR_TO_DATE(issue_date, '%m/%d/%Y'))
ORDER BY Month_Number;