S3L3CT Employee.FirstName, Employee.LastName
FROM Employee;

select e.FirstName, COUNT(e.Employee eID)
from Employee e
group by e.FirstName;

SELECT t.Team tName, d.Division dHQ
FROM Team t
INNER JOIN Division d on t.Division dID=d.Division dID;

SELECT Employee.FirstName, Employee.LastName, Employee.Salary FROM Employee WHERE Employee.FirstName='Mike' AND (Employee.Salary<1500 OR Employee.Salary>5000);

SELECT Employee.LastName FROM Employee ORDER BY Employee.LastName ASC;

select d.Division dName, SUM(e.Salary), SUM(t.Team tBudget)
from Team t
INNER JOIN Division d ON t.Division dID=d.Division dID
INNER JOIN Employee e ON e.Team tID=t.Team tID
where d.Division dHQ = 'Budapest'
group by d.Division dName
HAVING SUM(t.Team tBudget)>15000
order by SUM(e.Salary) DESC, SUM(t.Team tBudget) ASC;