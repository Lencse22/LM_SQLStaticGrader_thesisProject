select Employee.FirstName, Employee.LastName
from Employee;

SELECT Employee.FirstName, COUNT(Employee.EmployeeID)
FROM Employee
GROUP BY Employee.FirstName;

select Team.TeamName, Division.DivisionHQ from Team INNER JOIN Division on Team.DivisionID=Division.DivisionID;

SELECT Employee.FirstName, Employee.LastName, Employee.Salary
FROM Employee
WHERE Employee.FirstName='Mike' AND (Employee.Salary<1500 OR Employee.Salary<5000);

SELECT Employee.LastName
FROM Employee
ORDER BY Employee.LastName ASC;

select Division.DivisionName, SUM(Employee.Salary), SUM(Team.TeamBudget)
from Team
INNER JOIN Division ON Team.DivisionID=Division.DivisionID
INNER JOIN Employee ON Employee.TeamID=Team.TeamID
where Division.DivisionHQ = 'Budapest'
group by Division.DivisionName
HAVING SUM(Team.TeamBudget)>15000
order by SUM(Employee.Salary) DESC, SUM(Team.TeamBudget) ASC;