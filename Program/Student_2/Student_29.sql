S3L3CT Employee.FirstName, Employee.LastName
FROM Employee;

SELECT Employee.FirstName, COUNT(Employee.EmployeeID)
FROM Employee
GROUP BY Employee.FirstName;

SELECT something FROM somewhere;

SELECT something FROM somewhere;

SELECT * FROM Employee;

SELECT Division.DivisionName, SUM(Employee.Salary), SUM(Team.TeamBudget)
FROM Team
INNER JOIN Division ON Team.DivisionID=Division.DivisionID
INNER JOIN Employee ON Employee.TeamID=Team.TeamID
WHERE Division.DivisionHQ = 'Budapest'
GROUP BY Division.DivisionName
HAVING SUM(Team.TeamBudget)>15000
ORDER BY SUM(Employee.Salary) DESC, SUM(Team.TeamBudget) DESC;