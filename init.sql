CREATE TABLE lookup_table (
    id SERIAL PRIMARY KEY,
    x INTEGER UNIQUE,
    y INTEGER
);

INSERT INTO lookup_table (x, y)
VALUES
(10, 100),
(20, 200),
(30, 300),
(40, 400),
(50, 500),
(60, 600);