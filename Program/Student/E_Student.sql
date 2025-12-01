FROM Employee
SELECT Employee.FirstName, Employee.LastName;

GROUP BY Employee.FirstName
SELECT Employee.FirstName, COUNT(Employee.EmployeeID)
FROM Employee;

FROM Team
INNER JOIN Division on Team.DivisionID=Division.DivisionID
SELECT Team.TeamName, Division.DivisionHQ;

SELECT Employee.FirstName, Employee.LastName, Employee.Salary
WHERE Employee.FirstName='Mike' AND (Employee.Salary<1500 OR Employee.Salary>5000)
FROM Employee;

ORDER BY Employee.LastName ASC
SELECT Employee.LastName
FROM Employee;

HAVING SUM(Team.TeamBudget)>15000
SELECT Division.DivisionName, SUM(Employee.Salary), SUM(Team.TeamBudget)
FROM Team
INNER JOIN Division ON Team.DivisionID=Division.DivisionID
INNER JOIN Employee ON Employee.TeamID=Team.TeamID
WHERE Division.DivisionHQ = 'Budapest'
GROUP BY Division.DivisionName
ORDER BY SUM(Employee.Salary) DESC, SUM(Team.TeamBudget) ASC;