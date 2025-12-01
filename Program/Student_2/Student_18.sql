SELECT Employee.FirstName, Employee.LastName FROM Employee;

SELECT e.FirstName, COUNT(e.Employee eID)
FROM Employee e
GROUP BY e.FirstName;

SELECT t.Team tName, d.Division dHQ
FROM Team t
INNER JOIN Division d on t.Division dID=d.Division dID;

SELECT e.FirstName, e.LastName, e.Salary FROM Employee e WHERE e.FirstName='Mike' AND (e.Salary<1500 OR e.Salary>5000);

select Employee.LastName from Employee order by Employee.LastName ASC;

S3L3CT d.Division dName, SUM(e.Salary), SUM(t.Team tBudget) FROM Team t INNER JOIN Division d ON t.Division dID=d.Division dID INNER JOIN Employee e ON e.Team tID=t.Team tID WHERE d.Division dHQ = 'Budapest' GROUP BY d.Division dName HAVING SUM(t.Team tBudget)>15000 ORDER BY SUM(e.Salary) DESC, SUM(t.Team tBudget) ASC;