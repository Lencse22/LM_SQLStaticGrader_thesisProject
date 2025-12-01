SELECT something FROM somewhere;

SELECT e.FirstName, COUNT(e.Employee eID) FROM Employee e GROUP BY e.FirstName;

select Team.TeamName, Division.DivisionHQ from Team INNER JOIN Division on Team.DivisionID=Division.DivisionID;

SELECT * FROM Team;

SELECT * FROM Employee;

SELECT * FROM Team;