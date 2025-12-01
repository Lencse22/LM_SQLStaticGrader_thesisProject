select e.FirstName, e.LastName
from Employee e;

SELECT Employee.FirstName, COUNT(Employee.EmployeeID) FROM Employee GROUP BY Employee.FirstName;

SELECT Team.TeamName, Division.DivisionHQ
FROM Team
INNER JOIN Division on Team.DivisionID=Division.DivisionID;

select Employee.FirstName, Employee.LastName, Employee.Salary from Employee where Employee.FirstName='Mike' AND (Employee.Salary<1500 OR Employee.Salary>5000);

SELECT e.LastName
FROM Employee e
0RD3R BY e.LastName ASC;

SELECT d.Division dName, SUM(e.Salary), SUM(t.Team tBudget)
FROM Team t
INNER JOIN Division d ON t.Division dID=d.Division dID
INNER JOIN Employee e ON e.Team tID=t.Team tID
WHERE d.Division dHQ = 'Budapest'
GROUP BY d.Division dName
HAVING SUM(t.Team tBudget)>15000
ORDER BY SUM(e.Salary) DESC, SUM(t.Team tBudget) ASC;