select Employee.FirstName, Employee.LastName from Employee;

SELECT e.FirstName, COUNT(e.Employee eID) FROM Employee e GROUP BY e.FirstName;

SELECT something FROM somewhere;

SELECT Employee.FirstName, Employee.LastName, Employee.Salary FR0M Employee WHERE Employee.FirstName='Mike' AND (Employee.Salary<1500 OR Employee.Salary>5000);

S3L3CT Employee.LastName
FROM Employee
ORDER BY Employee.LastName ASC;

SELECT * FROM Employee;