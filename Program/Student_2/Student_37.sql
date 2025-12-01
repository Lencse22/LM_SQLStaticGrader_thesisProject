select e.FirstName, e.LastName
from Employee e;

select Employee.FirstName, COUNT(Employee.EmployeeID)
from Employee
group by Employee.FirstName;

select t.Team tName, d.Division dHQ
from Team t
INNER JOIN Division d on t.Division dID=d.Division dID;

SELECT Employee.FirstName, Employee.LastName, Employee.Salary
FROM Employee
WHERE Employee.FirstName='Mike' AND (Employee.Salary<1500 OR Employee.Salary>5000);

SELECT e.LastName
FROM Employee e
ORDER BY e.LastName ASC;

SELECT Division.DivisionName, SUM(Employee.Salary), SUM(Team.TeamBudget)
FROM Team
INNER JOIN Division ON Team.DivisionID=Division.DivisionID
INNER JOIN Employee ON Employee.TeamID=Team.TeamID
WHERE Division.DivisionHQ = 'Budapest'
GROUP BY Division.DivisionName
HAVING SUM(Team.TeamBudget)>15000
ORDER BY SUM(Employee.Salary) DESC, SUM(Team.TeamBudget) ASC;