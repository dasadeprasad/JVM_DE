Apache Hive: Overview and Notes
1. What it is

Apache Hive is an open-source data warehouse system built on top of Hadoop. It lets you query and manage huge datasets stored in distributed storage (HDFS, S3, and so on) using HiveQL, a SQL-like language, instead of writing low-level MapReduce code.

Hive was created at Facebook (around 2007-2008) so analysts who knew SQL could work with big data. It later became an Apache top-level project.

Key idea: Hive is not a database in the traditional sense. It is a SQL layer plus a metadata catalog over files. Your queries get translated into distributed jobs (Tez, Spark, or the older MapReduce).

2. Current status

Hive is still active. Version 4.0 added Iceberg integration, Docker support, runtime optimizations in Tez and LLAP, and Apache Ozone support. The Hive Metastore remains hugely important: it provides metadata access for clients including Hive, Impala, and Spark, so even teams that no longer run Hive queries often still use its metastore. 
apache
apache

In modern stacks, Hive is often used in two ways:

As a batch SQL engine on existing Hadoop or on-prem clusters.
As a metastore/catalog that Spark, Trino, Presto, and Impala share.
3. Architecture
Component	Role
Clients (CLI / Beeline / JDBC / ODBC)	Where users submit queries. Beeline is the modern CLI.
HiveServer2 (HS2)	Accepts client connections, handles sessions and concurrency, and runs the compiler.
Driver / Compiler / Optimizer	Parses HiveQL, validates it, builds a logical plan, optimizes it (Apache Calcite cost-based optimizer), and creates a physical plan.
Execution engine	Runs the plan on Tez (default), Spark, or MapReduce (legacy).
Hive Metastore (HMS)	Stores metadata: table schemas, partitions, locations, and statistics. Usually backed by MySQL or PostgreSQL.
Storage	HDFS, S3, ADLS, GCS, or Ozone, holding the actual data files.
LLAP	Long-lived daemons that cache data and give faster, interactive queries.
Query flow
SQL query → HiveServer2 → Parse → Optimize (Calcite) → DAG of tasks
        → Tez/Spark runs tasks on YARN → reads files from HDFS/S3
        → results returned to client
4. Data model
Database: a namespace.
Table: schema applied over files.
Partition: a subdirectory per value of a column (for example dt=2026-10-29). It makes queries skip irrelevant data.
Bucket: files hashed by a column into a fixed number of buckets. Helps with joins and sampling.
Managed vs external tables
	Managed (internal)	External
Who owns the data	Hive	You
DROP TABLE	Deletes metadata and data	Deletes metadata only
Typical use	Hive-controlled, ACID tables	Shared data, raw landing zones
sql
CREATE EXTERNAL TABLE sales (
  order_id BIGINT,
  amount   DECIMAL(10,2)
)
PARTITIONED BY (dt STRING)
STORED AS PARQUET
LOCATION 's3a://my-bucket/sales/';
5. File formats
Format	Notes
ORC	Hive’s native columnar format. Excellent compression and ACID support.
Parquet	Columnar and widely supported across engines.
Avro	Row-based, good for schema evolution and streaming.
Text / CSV / JSON	Simple but slow and large. Fine for landing data.

Best practice: convert to ORC or Parquet for anything you query repeatedly.

6. Key features
HiveQL: SQL-like, with joins, window functions, CTEs, and UDFs.
Schema-on-read: the schema is applied when you query, not when data is loaded.
ACID transactions: INSERT, UPDATE, DELETE, and MERGE on managed ORC tables.
Materialized views with automatic query rewriting.
Apache Iceberg support in Hive 4: Iceberg tables can be created like regular Hive external or ACID tables without adding extra jars. The integration includes branches and tags, DML, copy-on-write and merge-on-read modes, and a table migration command. 
apache
apache
Security: Kerberos, LDAP, and Apache Ranger integration. Hive 4 also adds SAML 2.0/JWT authentication. 
apache
Replication for disaster recovery.
Extensibility: custom UDFs, UDAFs, UDTFs, and SerDes (serializer/deserializer).
7. Common HiveQL examples
sql
-- Create and load
CREATE TABLE logs (ts TIMESTAMP, user_id STRING, url STRING)
PARTITIONED BY (dt STRING)
STORED AS ORC;

-- Dynamic partition insert
SET hive.exec.dynamic.partition.mode=nonstrict;
INSERT INTO TABLE logs PARTITION (dt)
SELECT ts, user_id, url, date_format(ts,'yyyy-MM-dd') FROM raw_logs;

-- Query with partition pruning
SELECT user_id, COUNT(*) AS hits
FROM logs
WHERE dt = '2026-10-28'
GROUP BY user_id
ORDER BY hits DESC
LIMIT 10;
8. Performance tuning
Partition on commonly filtered columns, but avoid too many small partitions.
Use ORC or Parquet with compression (Snappy or Zstd).
Run on Tez with vectorization enabled.
Enable the cost-based optimizer and collect statistics (ANALYZE TABLE ... COMPUTE STATISTICS).
Use map-side (broadcast) joins for small tables.
Use LLAP for interactive, low-latency queries.
Bucket large tables that are frequently joined on the same key.
Avoid the small files problem, and compact files regularly.
Use materialized views for repeated heavy aggregations.
9. Hive vs similar technologies
Compared with	Key difference
Traditional RDBMS	Hive is for large batch analytics, not low-latency transactions. It has weaker row-level update performance.
Spark SQL	Spark is generally faster and more flexible, using in-memory execution. Hive is more mature for metastore and governance.
Presto / Trino	Interactive, MPP, in-memory query engines. They often replace Hive for ad hoc queries but typically still use the Hive Metastore.
Impala	Low-latency SQL on Hadoop. It also shares the Hive Metastore.
BigQuery / Synapse	Managed cloud warehouses with no cluster to run. Hive requires you to operate (or rent) the Hadoop stack.
10. Cloud equivalents
AWS: Amazon EMR (Hive), Glue Data Catalog (Hive Metastore compatible), Athena (Presto/Trino-based)
Azure: HDInsight (Hive), Synapse and Databricks (can use a Hive metastore)
GCP: Dataproc (Hive), Dataproc Metastore, BigQuery as the managed alternative
11. Pros and cons

Strengths

Familiar SQL interface to big data
Scales to petabytes on cheap storage
Mature ecosystem and huge installed base
The Hive Metastore is a de facto standard catalog
Open source, with no license cost

Limitations

Higher query latency than modern engines (improved by Tez and LLAP)
Not designed for OLTP or frequent small updates
Requires cluster operation and tuning
Small files and partition sprawl can hurt badly
12. Typical use cases
Batch ETL and large-scale data transformation
Data warehousing on Hadoop or object storage
Log and clickstream analysis
Serving as the shared metastore for Spark, Trino, and Impala
Legacy and on-premises big data platforms
13. Quick revision summary
Hive = SQL (HiveQL) over big data files, translated to distributed jobs on Tez, Spark, or MapReduce.
Metastore = the catalog of table metadata, and the most enduring part of Hive.
Schema-on-read, partitioning, bucketing, and ORC/Parquet are the core ideas.
Managed vs external tables control who owns the data.
Hive 4 adds native Iceberg support, modern auth, and LLAP/Tez improvements.
It is best for batch analytics, not real-time or transactional workloads.