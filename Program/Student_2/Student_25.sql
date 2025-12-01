select Employee.FirstName, Employee.LastName from Employee;

SELECT Employee.FirstName, COUNT(Employee.EmployeeID)
FROM Employee
GROUP BY Employee.FirstName;

SELECT t.Team tName, d.Division dHQ
FROM Team t
INNER JOIN Division d on t.Division dID=d.Division dID;

SELECT e.FirstName, e.LastName, e.Salary
FR0M Employee e
WHERE e.FirstName='Mike' AND (e.Salary<1500 OR e.Salary>5000);

select Employee.LastName
from Employee
order by Employee.LastName ASC;

SELECT Division.DivisionName, SUM(Employee.Salary), SUM(Team.TeamBudget) FROM Team INNER JOIN Division ON Team.DivisionID=Division.DivisionID INNER JOIN Employee ON Employee.TeamID=Team.TeamID WHERE Division.DivisionHQ = 'Budapest' GROUP BY Division.DivisionName HAVING SUM(Team.TeamBudget)>15000 ORDER BY SUM(Employee.Salary) DESC, SUM(Team.TeamBudget) ASC;