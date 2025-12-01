SELECT something FROM somewhere;

SELECT Employee.FirstName, COUNT(Employee.EmployeeID)
FROM Employee
GROUP BY Employee.FirstName;

SELECT * FROM Employee;

SELECT Employee.FirstName, Employee.LastName, Employee.Salary FROM Employee WHERE Employee.FirstName='Mike' AND (Employee.Salary<1500 OR Employee.Salary>5000);

select Employee.LastName
from Employee
order by Employee.LastName ASC;

SELECT something FROM somewhere;