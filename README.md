# Customer Support Ticket & Resolution Time Analytics

A beginner-friendly Data Engineering project using **Python, MySQL, Linux, ETL and RDBMS**.

This project turns a simple CSV file of customer support tickets into useful reports. It helps a support team understand how many tickets arrive, how quickly they are resolved, which categories receive the most requests, and how many tickets remain open.

> **For beginners:** Think of the CSV as a spreadsheet containing support requests. Python checks and organises the rows. MySQL stores the clean records. SQL queries then answer business questions.

## 1. What problem does this solve?

A support team receives questions and complaints from customers. If the records stay in separate spreadsheets, it can be difficult to understand the team's workload and response performance.

This project creates one structured database and produces reports such as:

- How many tickets were received each day?
- What is the average time taken to resolve tickets?
- Which issue category receives the most tickets?
- How many tickets are still open or in progress?
- Which priority level has the most unresolved tickets?
- How many tickets were resolved within a target of 24 hours?

## 2. Technologies used

| Technology | How it is used |
|---|---|
| Python | Reads the CSV, validates records and loads data |
| MySQL | Stores ticket records in relational tables |
| SQL / RDBMS | Organises data and generates reports |
| ETL | Extracts, transforms and loads ticket data |
| Linux | Runs the ETL process using a shell script |

**Scope:** No Spark, Kafka, Airflow, cloud services, machine learning or advanced frameworks are used.

## 3. Project workflow

```mermaid
flowchart TD
    A["Support ticket CSV file"] --> B["Python: Extract"]
    B --> C["Validate and clean records"]
    C --> D["Transform dates and ticket fields"]
    D --> E["Load into MySQL"]
    E --> F["Relational tables"]
    F --> G["SQL analysis and reports"]
    G --> H["Ticket volume"]
    G --> I["Resolution time"]
    G --> J["Open tickets and priorities"]
```

### Workflow in plain English

1. **Extract:** Python reads the ticket spreadsheet saved as a CSV file.
2. **Transform:** Python checks required values, validates dates and calculates resolution duration.
3. **Load:** Clean ticket records are inserted into MySQL.
4. **Analyse:** SQL queries summarise ticket volume, status and resolution performance.

## 4. Folder structure

```text
customer-support-ticket-analytics/
├── data/
│   └── support_tickets.csv
├── sql/
│   ├── 01_create_database.sql
│   ├── 02_create_tables.sql
│   └── 03_analysis_queries.sql
├── src/
│   └── etl.py
├── scripts/
│   └── run_etl.sh
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 5. Database design

The project uses two related tables:

- `customers`: one row per sample customer.
- `support_tickets`: one row per support ticket, connected to a customer using `customer_id`.

This is a simple relational database design. A customer can have multiple support tickets.

## 6. Setup instructions

### Requirements

- Python 3
- MySQL Server 8.0+
- Linux or Ubuntu (WSL is fine)
- A terminal

### Step 1 — Create the database

Open MySQL and run:

```sql
SOURCE sql/01_create_database.sql;
SOURCE sql/02_create_tables.sql;
```

Or run each SQL file from MySQL Workbench.

### Step 2 — Configure the connection

Copy `.env.example` to `.env` and enter your own MySQL username and password.

```text
DB_HOST=localhost
DB_PORT=3306
DB_NAME=support_analytics
DB_USER=root
DB_PASSWORD=your_mysql_password
```

Do not upload `.env` to GitHub. It is excluded by `.gitignore`.

### Step 3 — Install the Python dependency

```bash
python3 -m pip install -r requirements.txt
```

### Step 4 — Run the ETL process

From the project root:

```bash
python3 src/etl.py
```

On Linux / Ubuntu, you can also run:

```bash
chmod +x scripts/run_etl.sh
./scripts/run_etl.sh
```

### Step 5 — View the reports

Open `sql/03_analysis_queries.sql` and run the queries in MySQL Workbench or the MySQL command line.

## 7. Example business reports

| Report | What it tells the support team |
|---|---|
| Daily ticket volume | Number of tickets received each day |
| Ticket status summary | Open, in-progress and resolved ticket counts |
| Average resolution time | Average hours required to resolve tickets |
| Category analysis | Most common customer issue categories |
| Priority analysis | Workload grouped by ticket priority |
| 24-hour resolution target | Resolved tickets completed within 24 hours |

## 8. Sample data and important notes

The included CSV contains **fictional sample records** created for learning. It does not contain real customer information.

- `created_at` is when the ticket was received.
- `resolved_at` is when it was resolved; it is blank for unresolved tickets.
- Resolution time is calculated only for resolved tickets.
- The 24-hour target is an example reporting threshold, not a claim about a real company's service policy.
- This is a learning project, not a production customer-support system.

## 9. Skills demonstrated

- Reading CSV data with Python
- Data validation and transformation
- Loading records into MySQL
- Primary keys and foreign keys
- Relational database design
- SQL filtering, grouping and aggregation
- Running Python scripts on Linux

## 10. Future improvements (using the same skill level)

- Add more sample ticket records.
- Add a monthly ticket summary query.
- Add validation for duplicate ticket IDs.
- Export SQL report results to CSV using Python.

---

**Project level:** Beginner to early intermediate  
**Main focus:** Practical ETL and relational database fundamentals
