SELECT Employee.FirstName, Employee.LastName
FROM Employee;

SELECT e.FirstName, COUNT(e.Employee eID)
FROM Employee e
GROUP BY e.FirstName;

select t.Team tName, d.Division dHQ
from Team t
INNER JOIN Division d on t.Division dID=d.Division dID;

SELECT Employee.FirstName, Employee.LastName, Employee.Salary
FROM Employee
WHERE Employee.FirstName='Mike' AND (Employee.Salary<1500 OR Employee.Salary<5000);

SELECT something FROM somewhere;

SELECT something FROM somewhere;