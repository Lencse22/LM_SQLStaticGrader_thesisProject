S3L3CT e.FirstName, e.LastName
FROM Employee e;

SELECT Employee.FirstName, COUNT(Employee.EmployeeID)
FROM Employee
GROUP BY Employee.FirstName;

SELECT t.Team tName, d.Division dHQ
FROM Team t
INNER JOIN Division d on t.Division dID=d.Division dID;

select Employee.FirstName, Employee.LastName, Employee.Salary
from Employee
where Employee.FirstName='Mike' AND (Employee.Salary<1500 OR Employee.Salary>5000);

SELECT something FROM somewhere;

SELECT Division.DivisionName, SUM(Employee.Salary), SUM(Team.TeamBudget)
FROM Team
INNER JOIN Division ON Team.DivisionID=Division.DivisionID
INNER JOIN Employee ON Employee.TeamID=Team.TeamID
WHERE Division.DivisionHQ = 'Budapest'
GROUP BY Division.DivisionName
HAVING SUM(Team.TeamBudget)>15000
ORDER BY SUM(Employee.Salary) DESC, SUM(Team.TeamBudget) DESC;