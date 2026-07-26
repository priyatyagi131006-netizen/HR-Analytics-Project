import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("DATA/WA_Fn-UseC_-HR-Employee-Attrition.csv")
print(df.head())

print("shape of dataset:")
print(df.shape)
print("datast information")
print(df.info())
print("column names:")
print(df.columns)
print("missing values:")
print(df.isnull().sum())
print("duplicate rows:")
print(df.duplicated().sum())
print(df["Attrition"].value_counts())


#==================================
#QUESTION 1:OVERALL ATTRITION ANALYSIS
#==================================
attrition_rate=(df["Attrition"].value_counts()["Yes"]/len(df))*100
print(f"Attrition Rate: {attrition_rate:.2f}%")
#VISUALIZATION=====================
attrition_count=df["Attrition"].value_counts()
plt.bar(attrition_count.index,attrition_count.values)
plt.title("attrition analysis")
plt.xlabel("attrition")
plt.ylabel("number of emplyoees")
plt.savefig("IMAGES/attrition_rate.png", dpi=300, bbox_inches="tight")
plt.show()
#INSIGHT:============================
#Total Employees = 1470
#Employees Left = 237
#Employees Stayed = 1233
#Overall Attrition Rate = 16.12%
"""Approximately 16 out of every 100 employees have left the company.
The company has a moderate attrition rate, which indicates employee retention
can be further analyzed by department, gender, overtime, and job satisfaction.
"""



#===================================
#QUESTION 2: DEPARTMENT WISE ATTRITION
#===================================
print(df[df["Attrition"]=="Yes"].groupby("Department").size())
#VISUALIZATION======================
department_attrition=df["Attrition"].value_counts()
plt.bar(department_attrition.index,department_attrition.values)
plt.title("department-wise attrition")
plt.xlabel("Department-wise Employee Attrition")
plt.ylabel("department")
plt.savefig("IMAGES/department_attrition.png", dpi=300, bbox_inches="tight")
plt.show()
#INSIGHT============================
"""Research & Development department has the highest number of employees leaving the company, followed by the Sales department.
The Human Resources department has the lowest attrition."""



#========================================
#QUESTION3:GENDER-WISE ANALYSIS
#========================================
gender_attrition=df[df["Attrition"]=="Yes"].groupby("Gender").size()
print(gender_attrition)
#VISUALIZATION===========================
plt.bar(gender_attrition.index,gender_attrition.values)
plt.title("Gender wise analysis")
plt.xlabel("Gender")
plt.ylabel("emplyoees left")
plt.savefig("IMAGES/gender_attrition.png", dpi=300, bbox_inches="tight")
plt.show()
#INSIGHT:=================================
"""Male employees have a higher number of attrition than female employees.
Further analysis is needed to determine whether this is due to a larger male workforce or
a genuinely higher attrition rate."""



#============================================
#QUESTION4:AGE DISTRIBUTION
#============================================
print(df["Age"].describe())
#VISUALIZATION===============================
plt.hist(df["Age"],bins=10)
plt.title("age distribution")
plt.xlabel("age")
plt.ylabel("no. of emplyoees")
plt.savefig("IMAGES/agedistribution.png", dpi=300, bbox_inches="tight")
plt.show()
#INSIGHT:=====================================
#Most employees belong to the 30–40 age group.




#==============================================
#QUESTION5:MONTHLY SALARY ANALYSIS
#==============================================
print(df["MonthlyIncome"].mean())
#VISUALIZATION=================================
plt.hist(df["MonthlyIncome"],bins=10)
plt.title("monthy salary analysis")
plt.xlabel("salary")
plt.ylabel("employees")
plt.savefig("IMAGES/monthly_income.png", dpi=300, bbox_inches="tight")
plt.show()
#INSIGHT:======================================
"""Most employees earn between ₹2,000 and ₹8,000 per month. 
Only a small number of employees fall into the higher salary ranges.
"""

#=============================================
# QUESTION6: OVERTIME VS ATTRITION
#=============================================
overtime_attrition=df.groupby("OverTime")["Attrition"].value_counts()
print(overtime_attrition)
#VISUALIZATION=================================
chart_area=df.groupby("OverTime")["Attrition"].value_counts().unstack()
chart_area.plot(kind="bar")
plt.title("overtime vs attrition")
plt.xlabel("overtime")
plt.ylabel("number of employees")
plt.savefig("IMAGES/overtime_attrition.png", dpi=300, bbox_inches="tight")
plt.show()
#INSIGHT======================================
"""Employees who work overtime have a higher number of employees leaving the company compared to employees who do not work overtime. 
This suggests overtime may be associated with higher employee attrition."""


#==============================================
#QUESTION7: JOBSATISFACTION VS ATTRITION
#=============================================
job_satisfaction = df[df["Attrition"] == "Yes"].groupby("JobSatisfaction").size()
print(job_satisfaction)
#VISUALIZATION=================================
job_satisfaction_rate=(df.groupby("JobSatisfaction")["Attrition"].value_counts(normalize=True).mul(100).unstack())
print(job_satisfaction_rate)
plt.bar(job_satisfaction_rate.index,job_satisfaction_rate["Yes"])
plt.title("jobsatisfaction vs attrition")
plt.xlabel("jobsatisfaction")
plt.ylabel("attrition rate")
plt.savefig("IMAGES/job_satisfaction_rate.png", dpi=300, bbox_inches="tight")
plt.show()
#INSIGHT:=========================================
"""Employees with Job Satisfaction = 1 have the highest attrition rate, while employees with Job Satisfaction = 4 have the lowest attrition rate.
 This indicates that lower job satisfaction is associated with higher employee attrition.
"""


#=============================================
#QUESTION8:YEARS AT COMPANY
#=============================================
left_employee=df[df["Attrition"]=="Yes"]
years_left=left_employee["YearsAtCompany"].value_counts().sort_index()
print(years_left)
#VISUALIZATION================================
plt.bar(years_left.index, years_left.values)
plt.title("Years at Company vs Employees Left")
plt.xlabel("Years at Company")
plt.ylabel("Number of Employees")
plt.savefig("IMAGES/years_left.png", dpi=300, bbox_inches="tight")
plt.show()
# INSIGHT:====================================
"""Most employees leave the company within their first 1–3 years. 
Employees who stay longer are less likely to leave, suggesting that retention improves with increased tenure.
"""


#==============================================
# QUESTION9: MARITAL STATUS  VS ATTRITION
#==============================================
mari_stat=(df.groupby("MaritalStatus")["Attrition"].value_counts(normalize=True).unstack())
print(mari_stat)
#==============================================
#VISUALIZATION=================================
plt.bar(mari_stat.index,mari_stat["Yes"])
plt.title("maritalstatus vs attrition")
plt.xlabel("marital status")
plt.ylabel("employee left")
plt.savefig("IMAGES/mari_stat.png", dpi=300, bbox_inches="tight")
plt.show()
#INSIGHT:======================================
""""Single employees have the highest attrition rate, while divorced employees have the lowest attrition rate.
This suggests that marital status may be associated with employee attrition, 
although it does not necessarily imply causation."""



