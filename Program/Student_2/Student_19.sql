select Employee.FirstName, Employee.LastName from Employee;

select Employee.FirstName, COUNT(Employee.EmployeeID)
from Employee
group by Employee.FirstName;

SELECT Team.TeamName, Division.DivisionHQ FROM Team INNER JOIN Division on Team.DivisionID=Division.DivisionID;

select e.FirstName, e.LastName, e.Salary
from Employee e
where e.FirstName='Mike' AND (e.Salary<1500 OR e.Salary>5000);

select e.LastName from Employee e order by e.LastName ASC;

SELECT Division.DivisionName, SUM(Employee.Salary), SUM(Team.TeamBudget) FROM Team INNER JOIN Division ON Team.DivisionID=Division.DivisionID INNER JOIN Employee ON Employee.TeamID=Team.TeamID WHERE Division.DivisionHQ = 'Budapest' GROUP BY Division.DivisionName HAVING SUM(Team.TeamBudget)>15000 ORDER BY SUM(Employee.Salary) DESC, SUM(Team.TeamBudget) ASC;