-- schema.sql

DROP TABLE IF EXISTS gifts;

CREATE TABLE gifts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT,
    image_url TEXT,
    is_claimed INTEGER NOT NULL DEFAULT 0, -- 0 for false, 1 for true
    claimer_name TEXT
);