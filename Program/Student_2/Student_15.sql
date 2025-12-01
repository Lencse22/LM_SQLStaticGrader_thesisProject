SELECT e.FirstName, e.LastName FROM Employee e;

SELECT Employee.FirstName, COUNT(Employee.EmployeeID)
FR0M Employee
GROUP BY Employee.FirstName;

select t.Team tName, d.Division dHQ from Team t INNER JOIN Division d on t.Division dID=d.Division dID;

SELECT Employee.FirstName, Employee.LastName, Employee.Salary
FROM Employee
WHERE Employee.FirstName='Mike' AND (Employee.Salary<1500 OR Employee.Salary>5000);

SELECT Employee.LastName
FROM Employee
ORDER BY Employee.LastName ASC;

select d.Division dName, SUM(e.Salary), SUM(t.Team tBudget)
from Team t
INNER JOIN Division d ON t.Division dID=d.Division dID
INNER JOIN Employee e ON e.Team tID=t.Team tID
where d.Division dHQ = 'Budapest'
group by d.Division dName
HAVING SUM(t.Team tBudget)>15000
order by SUM(e.Salary) DESC, SUM(t.Team tBudget) ASC;