Google BigQuery (GCP): Overview and Notes
1. What it is

BigQuery is Google Cloud’s fully managed, serverless data warehouse. You load data, write SQL, and Google handles the infrastructure: no servers, no indexes to tune, no clusters to size (unless you choose to reserve capacity). It handles everything from gigabytes to petabytes and also supports built-in ML, geospatial analysis, and real-time streaming.

Compared with Synapse, there are no pools to create or pause. You just run queries.

2. Core architecture

BigQuery separates storage from compute, and they scale independently.

Layer	Technology	What it does
Storage	Colossus (Google’s distributed file system), Capacitor columnar format	Stores data in compressed columns
Compute	Dremel execution engine	Runs queries as a tree of parallel workers
Network	Jupiter (Google’s petabit network)	Moves data between storage and compute quickly
Orchestration	Borg	Allocates compute resources

Slots are BigQuery’s unit of compute (roughly a virtual CPU). Every query consumes slots, and a big query is split across thousands of them in parallel.

Columnar storage means a query reads only the columns it references. This is why SELECT * is discouraged: it scans (and bills for) every column.

3. Resource hierarchy
Organization
  └── Project          (billing + access boundary)
        └── Dataset    (like a schema; sets region and default access)
              └── Table / View / Materialized view / Model / Routine
Project: holds billing and IAM.
Dataset: a container whose location (for example US, EU, asia-south1) is fixed at creation. Queries can’t join across regions directly.
Table types: native (managed), external (data stays in Cloud Storage, Drive, or similar), views, materialized views, and snapshots/clones.
4. Key features
Standard SQL (GoogleSQL), including arrays, structs, window functions, and scripting.
Partitioning: split a table by date/time, an integer range, or ingestion time. Queries filtering on the partition column scan less.
Clustering: sort data within partitions by up to four columns for faster filtered queries.
Streaming ingestion via the Storage Write API.
Batch loading from Cloud Storage (free to load) in Parquet, Avro, ORC, CSV, or JSON.
BigQuery ML: train and run models using SQL (CREATE MODEL), such as regression, classification, forecasting, and imports of TensorFlow models.
BI Engine: in-memory acceleration for dashboards.
BigLake and open table formats: query data in Cloud Storage with governance, including Iceberg tables.
Data sharing: Analytics Hub for sharing datasets across organizations without copying.
Federated queries to Cloud SQL, Spanner, and Bigtable.
Time travel: query a table as it was up to 7 days ago (configurable from 2 to 7 days).
Gemini in BigQuery: AI assistance for SQL and data exploration.
5. Pricing model

BigQuery has two main parts: storage and compute.

Compute (queries)
Model	How you pay	Notes
On-demand	$6.25 per TiB scanned, with Google allocating up to 2,000 concurrent slots per project	The first 1 TiB per month is free. No commitment and no setup.
Capacity (Editions)	Per slot-hour, with autoscaling	Editions offer pay-as-you-go pricing with autoscaling and optional one-year and three-year commitments. 
www.nops.io
 +2

Editions come in three tiers: Standard, Enterprise, and Enterprise Plus. One source puts Standard at about $0.04 per slot-hour and Enterprise at $0.06 per slot-hour, and notes that Standard Edition lacks features such as CMEK and BI Engine. The older flat-rate model has been retired, as it was deprecated and replaced by the Editions-based capacity model. 
techjacksolutions.com
 +3

Rule of thumb for choosing:

Low or spiky usage, ad hoc analysis: on-demand.
Heavy, steady, predictable usage: Editions. One breakdown estimates the break-even for 100 Standard slots at roughly 467 TiB scanned per month. 
redresscompliance
Storage
Active storage is for data modified in the last 90 days.
Long-term storage is for tables untouched for 90 days, billed at roughly half the active rate automatically.
Newer options let you choose physical (compressed) versus logical billing. Physical is often cheaper for highly compressible data.
The free tier includes 10 GiB of storage and 1 TiB of on-demand queries per month. 
techjacksolutions

Rates vary by region, so check the official pricing page before budgeting.

6. Cost control tips (very exam- and interview-relevant)
Never SELECT *. Name only the columns you need.
Partition and cluster large tables, and require a partition filter (require_partition_filter).
Use the dry run or query validator to see bytes scanned before running.
Note that LIMIT does not reduce bytes scanned on on-demand pricing.
Use materialized views for repeated aggregations.
Set maximum bytes billed on queries and quotas on projects.
Use expiration settings on temporary tables and datasets.
Prefer batch loads (free) over streaming when real-time isn’t needed.
Use the INFORMATION_SCHEMA views to find expensive queries.
7. Security and governance
IAM roles: BigQuery Admin, Data Editor, Data Viewer, User, Job User.
Column-level security via policy tags (Data Catalog / Dataplex).
Row-level security with row access policies.
Data masking for sensitive columns.
Encryption at rest by default, with optional customer-managed keys (CMEK).
VPC Service Controls to prevent data exfiltration.
Audit logs through Cloud Audit Logs.
Authorized views to share a slice of data without exposing the source tables.
8. Typical data flow
Sources (apps, databases, SaaS, logs, IoT)
     ↓  Pub/Sub → Dataflow (streaming)   |   Cloud Storage → load jobs (batch)
     ↓  Datastream / Data Transfer Service (CDC and SaaS)
BigQuery (raw → staging → curated datasets)
     ↓  SQL, Dataform / dbt, scheduled queries
Looker / Looker Studio / Connected Sheets / BigQuery ML
9. BigQuery vs Azure Synapse
Aspect	BigQuery	Azure Synapse
Model	Fully serverless	Mix of provisioned pools and serverless
Management effort	Very low, with no distribution keys or indexes	Higher: distribution, indexing, pausing/scaling pools
Compute unit	Slots	DWUs (dedicated) and vCores (Spark)
Pricing	Per TiB scanned or per slot-hour	Per DWU-hour, per TB (serverless), per vCore-hour
Tuning	Partitioning and clustering	Hash/round-robin/replicated distribution, indexes, statistics
Spark	Via Dataproc / BigQuery Spark procedures	Built-in Spark pools
BI	Looker, Looker Studio, Connected Sheets	Power BI
Roadmap	Active, with strong AI/Gemini integration	Maintenance mode, with Fabric as the successor
10. Common use cases
Enterprise data warehousing and analytics
Log and event analytics (for example, GA4 exports directly to BigQuery)
Marketing and product analytics
Real-time dashboards
ML on warehouse data without moving it
Cross-organization data sharing and monetization
11. Best practices
Design datasets by domain or layer (raw, staging, mart).
Use partition + cluster from day one on large tables.
Denormalize where it helps: BigQuery handles nested and repeated fields (STRUCT, ARRAY) well, which avoids expensive joins.
Choose a single region/multi-region deliberately, since it can’t be changed later.
Use scheduled queries, Dataform, or dbt for transformations.
Monitor spend with billing export to BigQuery and budget alerts.
Use service accounts with least privilege for pipelines.
12. Quick revision summary
BigQuery = serverless, columnar, MPP data warehouse on GCP.
Storage and compute are decoupled. The unit of compute is the slot.
Pricing: on-demand ($/TiB scanned) or Editions (slot-hours), plus storage.
Optimize cost with partitioning, clustering, and selecting only needed columns.
Built-in BigQuery ML, streaming, BI Engine, and strong governance tools.
Unlike Synapse, there is no infrastructure to manage.