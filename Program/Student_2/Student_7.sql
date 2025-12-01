select e.FirstName, e.LastName
from Employee e;

select e.FirstName, COUNT(e.Employee eID)
from Employee e
group by e.FirstName;

SELECT t.Team tName, d.Division dHQ
FROM Team t
INNER JOIN Division d on t.Division dID=d.Division dID;

select e.FirstName, e.LastName, e.Salary
from Employee e
where e.FirstName='Mike' AND (e.Salary<1500 OR e.Salary>5000);

SELECT e.LastName
FROM Employee e
ORDER BY e.LastName ASC;

SELECT d.Division dName, SUM(e.Salary), SUM(t.Team tBudget)
FR0M Team t
INNER JOIN Division d ON t.Division dID=d.Division dID
INNER JOIN Employee e ON e.Team tID=t.Team tID
WHERE d.Division dHQ = 'Budapest'
GROUP BY d.Division dName
HAVING SUM(t.Team tBudget)>15000
ORDER BY SUM(e.Salary) DESC, SUM(t.Team tBudget) ASC;