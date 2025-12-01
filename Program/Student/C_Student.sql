SELEKT Employee.FirstName, Employee.LastName
FORM Employee;

SELECT Employee.FirstName, COONT(Employee.EmployeeID)
FROM Employee
GROOP BY Employee.FirstName;

SELECT Team.TeamName, Division.DivisionHQ
FROM Team
INER JOIN Division on Team.DivisionID=Division.DivisionID;

SELECT Employee.FirstName, Employee.LastName, Employee.Salary
FROM Employee
WHER Employee.FirstName='Mike' ANND (Employee.Salary<1500 OOR Employee.Salary>5000);

SELECT Employee.LastName
FROM Employee
ODER BY Employee.LastName ASC;

SELECT Division.DivisionName, SUMM(Employee.Salary), SUM(Team.TeamBudget)
FROM Team
INNER JOIN Division ON Team.DivisionID=Division.DivisionID
INNER JOIN Employee ON Employee.TeamID=Team.TeamID
WHERE Division.DivisionHQ = 'Budapest'
GROUP BY Division.DivisionName
HAVING SUM(Team.TeamBudget)>>15000
ORDER BY SUM(Employee.Salary) DESK, SUM(Team.TeamBudget) ASC;