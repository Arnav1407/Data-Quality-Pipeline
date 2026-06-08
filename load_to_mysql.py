import pandas as pd
import mysql.connector
import os

DB_CONFIG = {
    'host' : 'localhost',
    'user' : 'root',
    'password' : 'Arnavsaxena@1407'
}

# 1 - loading cleaned file

print("Loading cleaned file...")

df = pd.read_csv('cleaned_data.csv')

print(f"  {len(df)} rows loaded")

# 2 - connecting to MySQL

print("\nStep 2: Connecting to MySQL...")

conn = mysql.connector.connect(**DB_CONFIG)
cursor = conn.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS hotel_analytics")
cursor.execute("USE hotel_analytics")
 
print("Connected! Database hotel_analytics is ready.")

# 3 - creating table
print("\nStep 3: Creating table...")

cursor.execute("DROP TABLE IF EXISTS bookings")

cursor.execute("""
               CREATE TABLE bookings (
               id INT AUTO_INCREMENT PRIMARY KEY,
               hotel VARCHAR(255),
               is_canceled INT,
               lead_time INT,
               country VARCHAR(255),
               market_segment VARCHAR(255),
               customer_type VARCHAR(255),
               adr FLOAT,
               reservation_status VARCHAR(255)
                )
               """)
print("Table bookings created.")

# 4 - inserting data
print("\nStep 4: Inserting data...")

cols_to_use = ['hotel', 'is_canceled', 'lead_time', 'country', 'market_segment', 'customer_type', 'adr', 'reservation_status'
               ]

df_insert = df[cols_to_use].copy()

df_insert = df_insert.where(pd.notnull(df_insert), None)

col_names = ", ".join(cols_to_use)
placeholders = ", ".join(["%s"] * len(cols_to_use))
insert_sql = f"INSERT INTO bookings({col_names}) VALUES ({placeholders})"

data= [tuple(row) for row in df_insert.itertuples(index=False)]

batch_size = 1000
for i in range(0, len(data), batch_size):
    batch = data[i : i + batch_size]
    cursor.executemany(insert_sql, batch)
    conn.commit()

    print(f" Inserted rows{i} to {min(i + batch_size, len(data))}...")

    print("Data insertion complete.")

# 5 - running queries

print("\nStep 5: Running queries...")

os.makedirs('output', exist_ok=True)

# Query 1
# Question: Which hotel has more cancellations?
cursor.execute("""
    SELECT
          hotel,
          COUNT(*) AS total_bookings,
          SUM(is_canceled) AS total_cancelled,
          ROUND(SUM(is_canceled) * 100.0 / COUNT(*), 1)  AS cancellation_rate_percent
        FROM bookings
        GROUP BY hotel
    """)

rows = cursor.fetchall()
cols = [col[0] for col in cursor.description]
pd.DataFrame(rows, columns=cols).to_csv('output/cancellation_by_hotel.csv', index=False)
print("Saved cancellation_by_hotel.csv")

# Query 2
# Question : Which market segment brings the most revenue?

cursor.execute("""
               SELECT
          market_segment,
          COUNT(*) AS total_bookings,
          ROUND(SUM(adr), 2) AS total_revenue,
          ROUND(AVG(adr), 2) AS avg_price_per_night
        FROM bookings
        WHERE is_canceled = 0
        GROUP BY market_segment
        ORDER BY total_revenue DESC
            """)
rows = cursor.fetchall()
cols = [col[0] for col in cursor.description]
pd.DataFrame(rows, columns=cols).to_csv('output/revenue_by_market_segment.csv', index=False)

print("Saved revenue_by_market_segment.csv")

# Query 3
# Question : Which countries do most customers come from?

cursor.execute("""
            SELECT
            country,
            COUNT(*) AS total_bookings
            FROM bookings
            WHERE is_canceled = 0
            GROUP BY country
            ORDER BY total_bookings DESC
            LIMIT 10
            """)
rows = cursor.fetchall()
cols = [col[0] for col in cursor.description] 
pd.DataFrame(rows, columns = cols).to_csv('output/top_countries.csv', index=False
                                          )

print("Saved top_countries.csv")

# Query 4
# Question : How far in advance do customers book their hotels?

cursor.execute("""
               SELECT
               customer_type,
               ROUND(AVG(lead_time), 1) AS avg_lead_time
               FROM bookings
               GROUP BY customer_type
               ORDER BY avg_lead_time DESC
               """)
rows = cursor.fetchall()
cols = [col[0] for col in cursor.description]
pd.DataFrame(rows, columns=cols).to_csv('output/lead_time_by_customer_type.csv', index=False)
print("Saved lead_time_by_customer_type.csv")

# Close connection
cursor.close()
conn.close()

print("\nAll done! MySQL connection closed.")

