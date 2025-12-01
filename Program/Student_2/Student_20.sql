SELECT Employee.FirstName, Employee.LastName FROM Employee;

SELECT Employee.FirstName, COUNT(Employee.EmployeeID)
FROM Employee
GROUP BY Employee.FirstName;

SELECT t.Team tName, d.Division dHQ
FROM Team t
INNER JOIN Division d on t.Division dID=d.Division dID;

select e.FirstName, e.LastName, e.Salary
from Employee e
where e.FirstName='Mike' AND (e.Salary<1500 OR e.Salary>5000);

select e.LastName from Employee e order by e.LastName ASC;

SELECT Division.DivisionName, SUM(Employee.Salary), SUM(Team.TeamBudget)
FROM Team
INNER JOIN Division ON Team.DivisionID=Division.DivisionID
INNER JOIN Employee ON Employee.TeamID=Team.TeamID
WHERE Division.DivisionHQ = 'Budapest'
GROUP BY Division.DivisionName
HAVING SUM(Team.TeamBudget)>15000
0RD3R BY SUM(Employee.Salary) DESC, SUM(Team.TeamBudget) ASC;