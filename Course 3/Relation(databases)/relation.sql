CREATE TABLE location (
       loc_date       DATE, -- datatype for dates
       person         VARCHAR, -- variable length string
       country        VARCHAR); -- semicolon ends statement

INSERT INTO location (loc_date, person, country) VALUES
       ('2025-05-21', 'Jarmo', 'Finland'), 
       ('2025-05-21', 'Mary', 'Sweden'),  
       ('2025-06-04', 'Jarmo', 'Germany'), 
       ('2025-06-10', 'Mary', 'Italy'),   
       ('2025-05-16', 'Gary', 'UK'),      
       ('2025-05-21', 'Gary', 'Sweden');

CREATE TABLE location (
       loc_date       DATE,
       person         VARCHAR,
       country        VARCHAR NOT NULL,
       PRIMARY KEY (loc_date, person));

CREATE TABLE location (
       loc_id         INT PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
       loc_date       DATE,
       person         VARCHAR,
       country        VARCHAR);
       
INSERT INTO location (loc_date, person, country) VALUES
       ('2025-05-21', 'Jarmo', 'Finland'), 
       ('2025-05-21', 'Mary', 'Sweden'),  
       ('2025-06-04', 'Jarmo', 'Germany'), 
       ('2025-06-10', 'Mary', 'Italy'),   
       ('2025-05-16', 'Gary', 'UK'),      
       ('2025-05-21', 'Gary', 'Sweden');

SELECT * FROM location;
