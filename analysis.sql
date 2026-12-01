SELECT department, COUNT(*) AS headcount,
SUM(CASE WHEN attrition='Yes' THEN 1 ELSE 0 END) AS leavers,
ROUND(100.0*SUM(CASE WHEN attrition='Yes' THEN 1 ELSE 0 END)/COUNT(*),1) AS attrition_rate_pct
FROM hr_employee_data GROUP BY department ORDER BY attrition_rate_pct DESC;
SELECT overtime, COUNT(*) AS employees,
ROUND(100.0*SUM(CASE WHEN attrition='Yes' THEN 1 ELSE 0 END)/COUNT(*),1) AS attrition_rate_pct
FROM hr_employee_data GROUP BY overtime;
SELECT years_at_company, COUNT(*) AS employees FROM hr_employee_data GROUP BY years_at_company ORDER BY years_at_company;
