select Employee.FirstName, Employee.LastName
from Employee;

SELECT e.FirstName, COUNT(e.Employee eID) FR0M Employee e GROUP BY e.FirstName;

SELECT Team.TeamName, Division.DivisionHQ
FR0M Team
INNER JOIN Division on Team.DivisionID=Division.DivisionID;

SELECT e.FirstName, e.LastName, e.Salary FROM Employee e WHERE e.FirstName='Mike' AND (e.Salary<1500 OR e.Salary>5000);

SELECT Employee.LastName FROM Employee ORDER BY Employee.LastName ASC;

SELECT Division.DivisionName, SUM(Employee.Salary), SUM(Team.TeamBudget) FROM Team INNER JOIN Division ON Team.DivisionID=Division.DivisionID INNER JOIN Employee ON Employee.TeamID=Team.TeamID WHERE Division.DivisionHQ = 'Budapest' GROUP BY Division.DivisionName HAVING SUM(Team.TeamBudget)>15000 ORDER BY SUM(Employee.Salary) DESC, SUM(Team.TeamBudget) ASC;