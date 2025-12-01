SELECT Employee.FirstName, Employee.LastName FROM Employee;

SELECT something FROM somewhere;

SELECT Team.TeamName, Division.DivisionHQ
FROM Team
INNER JOIN Division on Team.DivisionID=Division.DivisionID;

SELECT * FROM Employee;

select e.LastName
from Employee e
order by e.LastName ASC;

SELECT * FROM Employee;