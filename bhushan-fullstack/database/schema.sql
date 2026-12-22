CREATE TABLE IF NOT EXISTS orders (
    id     TEXT PRIMARY KEY,
    item   TEXT NOT NULL,
    price  INTEGER NOT NULL,
    name   TEXT NOT NULL,
    phone  TEXT NOT NULL,
    status TEXT NOT NULL,
    date   TEXT NOT NULL
);
