"""
Project 3: The Data Warehouse
Connects to the RDS MySQL instance and verifies the Interns table.

NOTE: If your RDS instance is in a private subnet (public access = No),
you must first open an SSH tunnel through a bastion EC2 host, e.g.:

    ssh -i bastion-key.pem -L 3306:<RDS_ENDPOINT>:3306 ec2-user@<BASTION_PUBLIC_IP>

Then keep that terminal open and run this script in a separate terminal,
using host='127.0.0.1' below instead of the real RDS endpoint.

Install dependency first:
    pip install pymysql
"""

import pymysql
import os

# --- Fill these in (better: use environment variables, never hardcode in real projects) ---
DB_HOST = os.getenv("DB_HOST", "127.0.0.1")       # RDS endpoint, or 127.0.0.1 if tunneling
DB_PORT = int(os.getenv("DB_PORT", 3306))
DB_USER = os.getenv("DB_USER", "admin")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")         # set this in your environment, don't hardcode
DB_NAME = os.getenv("DB_NAME", "interndb")

def main():
    conn = pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
    )
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Interns;")
            rows = cursor.fetchall()
            print("InternID | Name | Role | Email")
            print("-" * 60)
            for row in rows:
                print(row)
    finally:
        conn.close()

if __name__ == "__main__":
    main()
