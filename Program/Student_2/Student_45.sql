SELECT Employee.FirstName, Employee.LastName
FROM Employee;

SELECT Employee.FirstName, COUNT(Employee.EmployeeID)
FROM Employee
GROUP BY Employee.FirstName;

SELECT Team.TeamName, Division.DivisionHQ
FROM Team
INNER JOIN Division on Team.DivisionID=Division.DivisionID;

SELECT e.FirstName, e.LastName, e.Salary
FROM Employee e
WHERE e.FirstName='Mike' AND (e.Salary<1500 OR e.Salary>5000);

SELECT Employee.LastName FROM Employee ORDER BY Employee.LastName ASC;

SELECT something FROM somewhere;