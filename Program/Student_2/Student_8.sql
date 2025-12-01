select Employee.FirstName, Employee.LastName
from Employee;

select Employee.FirstName, COUNT(Employee.EmployeeID)
from Employee
group by Employee.FirstName;

select Team.TeamName, Division.DivisionHQ
from Team
INNER JOIN Division on Team.DivisionID=Division.DivisionID;

select Employee.FirstName, Employee.LastName, Employee.Salary
from Employee
where Employee.FirstName='Mike' AND (Employee.Salary<1500 OR Employee.Salary>5000);

SELECT Employee.LastName
FROM Employee
ORDER BY Employee.LastName ASC;

select d.Division dName, SUM(e.Salary), SUM(t.Team tBudget)
from Team t
INNER JOIN Division d ON t.Division dID=d.Division dID
INNER JOIN Employee e ON e.Team tID=t.Team tID
where d.Division dHQ = 'Budapest'
group by d.Division dName
HAVING SUM(t.Team tBudget)>15000
order by SUM(e.Salary) DESC, SUM(t.Team tBudget) ASC;