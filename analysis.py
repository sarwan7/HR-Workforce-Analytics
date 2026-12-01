from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parent; O=R/"outputs"; O.mkdir(exist_ok=True)
d=pd.read_csv(R/"data/hr_employee_data_raw.csv")
d["job_satisfaction"]=d.job_satisfaction.fillna(d.job_satisfaction.median())
g=d.groupby("department").agg(headcount=("employee_id","nunique"),leavers=("attrition",lambda s:(s=="Yes").sum()),avg_salary=("monthly_salary_pkr","mean"),avg_satisfaction=("job_satisfaction","mean")).reset_index()
g["attrition_rate_pct"]=(g.leavers/g.headcount*100).round(1)
t=d.groupby("years_at_company").agg(headcount=("employee_id","size"),leavers=("attrition",lambda s:(s=="Yes").sum())).reset_index()
t["attrition_rate_pct"]=(t.leavers/t.headcount*100).round(1)
o=d.groupby("overtime").agg(headcount=("employee_id","size"),leavers=("attrition",lambda s:(s=="Yes").sum())).reset_index()
o["attrition_rate_pct"]=(o.leavers/o.headcount*100).round(1)
k=pd.DataFrame({"metric":["Employees","Leavers","Attrition rate (%)","Average monthly salary PKR","Average satisfaction"],"value":[len(d),(d.attrition=="Yes").sum(),round((d.attrition=="Yes").mean()*100,1),round(d.monthly_salary_pkr.mean()),round(d.job_satisfaction.mean(),2)]})
for n,x in [("cleaned_employee_data.csv",d),("department_summary.csv",g),("tenure_attrition.csv",t),("overtime_summary.csv",o),("hr_kpis.csv",k)]: x.to_csv(O/n,index=False)
for x,a,b,title,f,kind in [(g,"department","attrition_rate_pct","Attrition Rate by Department","attrition_by_department.png","bar"),(t,"years_at_company","attrition_rate_pct","Attrition Rate by Tenure","attrition_by_tenure.png","line"),(o,"overtime","attrition_rate_pct","Attrition by Overtime","overtime_attrition.png","bar")]:
 plt.figure(figsize=(8,4.5))
 if kind=="line": plt.plot(x[a],x[b],marker="o")
 else: plt.bar(x[a],x[b])
 plt.title(title); plt.ylabel("Attrition rate (%)"); plt.tight_layout(); plt.savefig(O/f,dpi=150); plt.close()
print("HR KPIs\n",k.to_string(index=False))
