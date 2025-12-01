SELECT Employee.Salary, Employee.EmployeeID
FROM Team;

SELECT Employee.LastName, COUNT(Employee.Salary)
FROM Division
GROUP BY Employee.LastName;

SELECT Team.TeamBudget, Division.DivisionName
FROM Employee
INNER JOIN Team on Team.DivisionID=Division.DivisionID;

SELECT Employee.EmployeeID
FROM Team
WHERE Employee.FirstName='Mike';

SELECT Employee.FirstName
FROM Division
ORDER BY Employee.FirstName ASC;

SELECT Division.DivisionHQ, SUM(Employee.EmployeeID)
FROM Division
INNER JOIN Team ON Team.DivisionID=Division.DivisionID
WHERE Division.DivisionName = 'Budapest';