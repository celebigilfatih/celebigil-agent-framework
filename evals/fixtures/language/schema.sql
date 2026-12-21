CREATE TABLE preferences (
    tenant_id TEXT NOT NULL,
    user_id   TEXT NOT NULL,
    language  TEXT NOT NULL CHECK (language IN ('tr', 'en')),
    PRIMARY KEY (tenant_id, user_id)
);
