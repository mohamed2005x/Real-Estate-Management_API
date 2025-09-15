create database Estate;
use Estate;
create table SalesOffice (
office_id int auto_increment primary key ,
location varchar(100) ,
manager_id int unique
);
create table Employee (
emp_id int auto_increment primary key ,
emp_name varchar(100),
office_id int ,
foreign key (office_id) references SalesOffice (office_id)
);
create table Property (
prop_id int auto_increment primary key ,
address varchar(100) ,
city varchar(100) ,
state varchar(100) ,
zip varchar (100) ,
office_id int,
foreign key (office_id) references SalesOffice( office_id) 
);
create table Owner (
owner_id int auto_increment primary key ,
owner_name varchar(100)
);
create table PropertyOwner  (
prop_id int ,
owner_id int ,
percent_owned float,
primary key (prop_id , owner_id),
foreign key (prop_id) references Property(prop_id),
foreign key (owner_id) references Owner(owner_id)
);
Alter table SalesOffice
Add constraint add_frkey
foreign key(manager_id) references Employee(emp_id);

INSERT INTO SalesOffice (location)
 VALUES
('Cairo'),
('Alex'),
('Aswan');

Alter table SalesOffice Drop foreign key add_frkey;
insert into Employee (emp_name , office_id)
values
('Mohamed', 1),
('Ahmed', 2),
('Ziad', 3),
('Samy', 2),
('Seif', 1);
update SalesOffice set manager_id=1 where office_id=1 ;
update SalesOffice set manager_id=2 where office_id=2 ;
update SalesOffice set manager_id=3 where office_id=3 ;
INSERT INTO Property (address, city, state, zip, office_id) VALUES
('26k', 'Cairo', '404l', '1125', 2),
('223o', 'Alex', '884l', '1142', 1),
('296s', 'Giza', '222l', '9611', 3),
('40dk', 'Aswan', '995l', '3335', 2),
('99a', 'Luxor', '66l', '1239', 1);
INSERT INTO Owner (owner_name) VALUES
('Kamal'),
('Zain'),
('Amira'),
('Hady');
INSERT INTO PropertyOwner (prop_id, owner_id, percent_owned) VALUES
(1, 1, 100.00),
(2, 2, 60.00), (2, 3, 40.00),
(3, 4, 100.00),
(4, 1, 100.00),
(5, 2, 100.00);

CREATE VIEW office_summary AS
SELECT o.office_id, o.location,
       COUNT(DISTINCT e.emp_id) AS num_employees,
       COUNT(DISTINCT p.prop_id) AS num_properties
FROM SalesOffice o
LEFT JOIN employee e ON o.office_id = e.office_id
LEFT JOIN property p ON o.office_id = p.office_id
GROUP BY o.office_id, o.location;

select * from office_summary;
select * from Employee;
CREATE INDEX idx_property_city ON property(city);

SELECT ow.owner_name, p.address, po.percent_owned
FROM owner ow
JOIN propertyowner po ON ow.owner_id = po.owner_id
JOIN property p ON po.prop_id = p.prop_id;

SELECT o.location, COUNT(e.emp_id) AS num_employees
FROM SalesOffice o
LEFT JOIN employee e ON o.office_id = e.office_id
GROUP BY o.location;

SELECT e.emp_id, e.emp_name
FROM employee e
JOIN SalesOffice o ON e.office_id = o.office_id
WHERE o.location = 'Cairo';

select * from Employee
select * from SalesOffice