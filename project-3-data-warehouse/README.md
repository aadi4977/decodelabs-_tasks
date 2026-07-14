# Project 3: The Data Warehouse

Cloud Computing Internship — DecodeLabs

## Scenario
An e-commerce company needs to move off Excel spreadsheets and into a
scalable, secure cloud database to store customer/intern records reliably.

## What Was Built
- Provisioned an **Amazon RDS (MySQL)** instance in a **private subnet**
  (public access disabled).
- Created a **Security Group** restricted to inbound TCP port `3306` only.
- Designed the `Interns` table with `PRIMARY KEY`, `UNIQUE`, and `NOT NULL`
  constraints (see `schema.sql`).
- Inserted dummy records to test persistence (see `seed_data.sql`).
- (Bonus) Connected to the database from a local machine using Python +
  `pymysql`, tunneled through an SSH bastion host (see `connect.py`).

## Files
| File | Purpose |
|---|---|
| `schema.sql` | Creates the `Interns` table |
| `seed_data.sql` | Inserts test records + verification query |
| `connect.py` | Python script to connect and query the database |
| `.gitignore` | Excludes credentials/keys from version control |

## Architecture
```
Local Machine --SSH--> EC2 Bastion Host (public subnet) --3306--> RDS MySQL (private subnet)
```

## Milestone Checklist
- [x] Provisioned MySQL RDS instance in a private subnet
- [x] Security Group locked to port 3306
- [x] Interns table with PK / UNIQUE / NOT NULL constraints
- [x] Multiple dummy records inserted
- [ ] Screenshot of successful SELECT query (add to `/screenshots`)
