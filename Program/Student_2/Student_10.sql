SELECT e.FirstName, e.LastName FROM Employee e;

SELECT e.FirstName, COUNT(e.Employee eID)
FROM Employee e
GROUP BY e.FirstName;

SELECT Team.TeamName, Division.DivisionHQ FROM Team INNER JOIN Division on Team.DivisionID=Division.DivisionID;

select Employee.FirstName, Employee.LastName, Employee.Salary from Employee where Employee.FirstName='Mike' AND (Employee.Salary<1500 OR Employee.Salary>5000);

select e.LastName
from Employee e
order by e.LastName ASC;

select Division.DivisionName, SUM(Employee.Salary), SUM(Team.TeamBudget)
from Team
INNER JOIN Division ON Team.DivisionID=Division.DivisionID
INNER JOIN Employee ON Employee.TeamID=Team.TeamID
where Division.DivisionHQ = 'Budapest'
group by Division.DivisionName
HAVING SUM(Team.TeamBudget)>15000
order by SUM(Employee.Salary) DESC, SUM(Team.TeamBudget) ASC;