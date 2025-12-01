select e.FirstName, e.LastName
from Employee e;

SELECT Employee.FirstName, COUNT(Employee.EmployeeID)
FROM Employee
GROUP BY Employee.FirstName;

SELECT something FROM somewhere;

SELECT something FROM somewhere;

SELECT * FROM Team;

select Division.DivisionName, SUM(Employee.Salary), SUM(Team.TeamBudget)
from Team
INNER JOIN Division ON Team.DivisionID=Division.DivisionID
INNER JOIN Employee ON Employee.TeamID=Team.TeamID
where Division.DivisionHQ = 'Budapest'
group by Division.DivisionName
HAVING SUM(Team.TeamBudget)>15000
order by SUM(Employee.Salary) DESC, SUM(Team.TeamBudget) ASC;