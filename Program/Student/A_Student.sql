-- Ez az elso feladat megoldasa
SELECT e.FirstName, e.LastName
FROM Employee AS e;

/* Masodik feladat
   Csoportositas keresztnev alapjan
*/
SELECT emp.FirstName, COUNT(emp.EmployeeID)
FROM Employee emp
GROUP BY emp.FirstName;

-- Harmadik feladat joinnal
SELECT t.TeamName, d.DivisionHQ
FROM Team AS t
INNER JOIN Division AS d on t.DivisionID=d.DivisionID;

-- Negyedik feladat szuressel
SELECT e.FirstName, e.LastName, e.Salary
FROM Employee e
WHERE e.FirstName='Mike' AND (e.Salary<1500 OR e.Salary>5000);

-- Otodik feladat rendezessel
SELECT munkavallalo.LastName
FROM Employee munkavallalo
ORDER BY munkavallalo.LastName ASC;

/* Hatodik feladat
   Osszetett lekerdezes
*/
SELECT d.DivisionName, SUM(e.Salary), SUM(t.TeamBudget)
FROM Team t
INNER JOIN Division d ON t.DivisionID=d.DivisionID
INNER JOIN Employee e ON e.TeamID=t.TeamID
WHERE d.DivisionHQ = 'Budapest'
GROUP BY d.DivisionName
HAVING SUM(t.TeamBudget)>15000
ORDER BY SUM(e.Salary) DESC, SUM(t.TeamBudget) ASC;
