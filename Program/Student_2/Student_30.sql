SELECT Employee.FirstName, Employee.LastName
FROM Employee;

SELECT * FROM Employee;

SELECT Team.TeamName, Division.DivisionHQ
FROM Team
INNER JOIN Division on Team.DivisionID=Division.DivisionID;

SELECT Employee.FirstName, Employee.LastName, Employee.Salary
FROM Employee
WHERE Employee.FirstName='Mike' AND (Employee.Salary<1500 OR Employee.Salary<5000);

SELECT something FROM somewhere;

SELECT Division.DivisionName, SUM(Employee.Salary), SUM(Team.TeamBudget)
FROM Team
INNER JOIN Division ON Team.DivisionID=Division.DivisionID
INNER JOIN Employee ON Employee.TeamID=Team.TeamID
WHERE Division.DivisionHQ = 'Budapest'
GROUP BY Division.DivisionName
HAVING SUM(Team.TeamBudget)>15000
ORDER BY SUM(Employee.Salary) DESC, SUM(Team.TeamBudget) ASC;