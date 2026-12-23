# SQL indexes

Indexes can speed up lookups but consume storage and add write overhead. Use EXPLAIN to inspect a query plan.

```sql
CREATE INDEX idx_users_email ON users(email);
```
