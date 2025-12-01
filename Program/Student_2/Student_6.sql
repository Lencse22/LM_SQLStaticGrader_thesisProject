S3L3CT Employee.FirstName, Employee.LastName FROM Employee;

select e.FirstName, COUNT(e.Employee eID) from Employee e group by e.FirstName;

SELECT Team.TeamName, Division.DivisionHQ FROM Team INNER JOIN Division on Team.DivisionID=Division.DivisionID;

select e.FirstName, e.LastName, e.Salary
from Employee e
where e.FirstName='Mike' AND (e.Salary<1500 OR e.Salary>5000);

SELECT e.LastName
FROM Employee e
ORDER BY e.LastName ASC;

select Division.DivisionName, SUM(Employee.Salary), SUM(Team.TeamBudget) from Team INNER JOIN Division ON Team.DivisionID=Division.DivisionID INNER JOIN Employee ON Employee.TeamID=Team.TeamID where Division.DivisionHQ = 'Budapest' group by Division.DivisionName HAVING SUM(Team.TeamBudget)>15000 order by SUM(Employee.Salary) DESC, SUM(Team.TeamBudget) ASC;