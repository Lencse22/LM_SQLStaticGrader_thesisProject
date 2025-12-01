select e.FirstName, e.LastName
from Employee e;

SELECT e.FirstName, COUNT(e.Employee eID)
FROM Employee e
GROUP BY e.FirstName;

select Team.TeamName, Division.DivisionHQ
from Team
INNER JOIN Division on Team.DivisionID=Division.DivisionID;

SELECT Employee.FirstName, Employee.LastName, Employee.Salary FROM Employee WHERE Employee.FirstName='Mike' AND (Employee.Salary<1500 OR Employee.Salary>5000);

select Employee.LastName
from Employee
order by Employee.LastName ASC;

SELECT Division.DivisionName, SUM(Employee.Salary), SUM(Team.TeamBudget) FROM Team INNER JOIN Division ON Team.DivisionID=Division.DivisionID INNER JOIN Employee ON Employee.TeamID=Team.TeamID WHERE Division.DivisionHQ = 'Budapest' GROUP BY Division.DivisionName HAVING SUM(Team.TeamBudget)>15000 ORDER BY SUM(Employee.Salary) DESC, SUM(Team.TeamBudget) ASC;