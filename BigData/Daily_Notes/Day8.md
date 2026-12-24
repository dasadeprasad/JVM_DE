#-------------day 8 ----------------
Q1.What is the use of RecordReader in Hadoop?
RecordReader converts raw, byte-oriented input splits into key-value pairs that a Mapper can process.
• Bridges InputSplit and Mapper: InputFormat splits input files into logical chunks (InputSplit), and RecordReader reads data within those split boundaries one record at a time until the split ends.
• Handles Record Boundaries: If a line or record crosses an HDFS block boundary, RecordReader ensures the full record is read cleanly without cutting lines in half.
• Default Behavior: With TextInputFormat, the default LineRecordReader treats each line's byte offset as the key and the line text as the value.


Q2.Name some of the major organizations globally that use Hadoop?
Many global tech, finance, and retail organizations rely on Hadoop or Hadoop-ecosystem technologies for large-scale storage and batch processing:
• Technology & Social Media: Yahoo! (an early pioneer and major contributor), Meta (Facebook), LinkedIn, X (Twitter), and Adobe.
• E-Commerce & Streaming: Amazon, eBay, Alibaba, Netflix, and Spotify.
• Finance & Telecom: JPMorgan Chase, Morgan Stanley, Bank of America, and British Telecom.



Q3.how to increment the data in sqoop?
Sqoop performs incremental imports using the --incremental, --check-column, and --last-value arguments to fetch only new or updated rows rather than reloading an entire table.
Sqoop supports two incremental modes:
• append mode: Used when new rows are added with an increasing ID or sequence number. It imports rows where --check-column is greater than --last-value.
• lastmodified mode: Used when existing rows are also updated. It checks a timestamp column (--check-column) and fetches rows modified after --last-value.


Q4.sqoop import and export comand.

Sqoop Import (RDBMS to HDFS):
bash
sqoop import \
  --connect jdbc:mysql://localhost:3306/company_db \
  --username root \
  --password password \
  --table employees \
  --target-dir /user/hadoop/employees_data \
  --m 1

Sqoop Incremental Import Example:
bash
sqoop import \
  --connect jdbc:mysql://localhost:3306/company_db \
  --username root \
  --password password \
  --table employees \
  --incremental append \
  --check-column emp_id \
  --last-value 105 \
  --m 1  

Sqoop Export (HDFS to RDBMS):
(Note: The target table must already exist in the relational database before running export.)
bash
sqoop export \
  --connect jdbc:mysql://localhost:3306/company_db \
  --username root \
  --password password \
  --table employees_export \
  --export-dir /user/hadoop/employees_data \
  --input-fields-terminated-by ',' \
  --m 1



Q5.Explain the core components of Hadoop.

Apache Hadoop consists of four core modules:
1. HDFS (Hadoop Distributed File System): The storage layer that splits large files into blocks (typically 128 MB) and replicates them across commodity nodes using a Master/Worker (NameNode and DataNode) architecture.
2. YARN (Yet Another Resource Negotiator): The cluster resource management and job scheduling layer (ResourceManager and NodeManager) that allocates CPU and memory to applications.
3. MapReduce: The distributed parallel processing framework that processes massive datasets in two main stages: Map (filtering/transforming) and Reduce (aggregating/summarizing).
4. Hadoop Common: The shared Java libraries, utilities, and filesystem abstractions required by all other Hadoop modules.



Q6. How to deploy a Big Data Model? Mention the key steps involved.
Deploying a Big Data solution or analytical model typically follows six key phases:
1. Define Objectives & Requirements: Identify business KPIs, data volume/velocity needs, and success criteria.
2. Data Ingestion & Collection: Build batch (e.g., Sqoop) and streaming (e.g., Kafka) pipelines to pull data from raw sources into staging storage.
3. Data Storage & Modeling: Design the storage architecture (Data Lake on HDFS/S3 or Data Warehouse) using optimized file formats like Parquet or ORC with proper partitioning.
4. Data Processing & Transformation: Clean, validate, and transform raw data into curated datasets or train machine learning models using engines like Apache Spark or MapReduce.
5. Testing & Environment Promotion: Validate code, data quality, and performance across Dev -> UAT (Testing) -> Production environments using CI/CD pipelines and automated schedulers (like Apache Airflow or Oozie).
6. Serving, Monitoring & Maintenance: Expose results via BI dashboards or APIs, enforce security/governance, and continuously monitor cluster health and pipeline logs.



Q7. What is a Zookeeper? What are the benefits of using a zookeeper?
Apache ZooKeeper is an open-source, centralized coordination service for distributed systems. It manages configuration, naming, synchronization, and group membership across large clusters (such as Hadoop HA, HBase, and Kafka).
Key Benefits:
• High Availability & Fault Tolerance: Eliminates single points of failure by running across a cluster of servers (an ensemble) and automating leader election/failover.
• Prevents Race Conditions & Deadlocks: Serializes updates and provides distributed locks so multiple nodes do not corrupt shared resources.
• Centralized Configuration Management: Stores cluster configuration in one place so all nodes read consistent settings.
• Real-Time Change Notifications: Uses Watches to alert client nodes immediately when a cluster state or configuration changes.


Q8. What is HBase?
Apache HBase is an open-source, distributed, non-relational (NoSQL) column-family database built on top of HDFS.
• Purpose: Unlike HDFS (which is optimized for sequential batch reads/writes), HBase provides random, real-time read/write access to massive datasets containing billions of rows and millions of columns.
• Key Characteristics: It is schema-less (columns can be added dynamically per row), stores data sorted by Row Key, scales horizontally across RegionServers, and uses ZooKeeper for cluster coordination.



Q9. What is a Combiner?
A Combiner (often called a "mini-reducer") is an optional optimization class in MapReduce that runs locally on a Mapper node's output before data is sent over the network to the Reducer.
• Purpose: It aggregates duplicate keys locally on the map side, drastically reducing network bandwidth usage and speeding up the Shuffle and Sort phase.
• Constraint: Because a Combiner may run zero, one, or multiple times, it can only be used for associative and commutative operations (such as SUM, MAX, MIN, or COUNT, but not AVERAGE).



Q10.zookeeper arch?
ZooKeeper follows a Client-Server architecture organized into an Ensemble (a cluster of an odd number of servers, such as 3 or 5, to maintain a majority quorum):
• Leader: A single server dynamically elected by the ensemble. All write requests go through the Leader, which broadcasts updates to followers using the ZAB (ZooKeeper Atomic Broadcast) protocol.
• Followers: Servers that handle read requests from clients directly, forward write requests to the Leader, and vote on state updates and leader elections.
• Observers (Optional): Non-voting nodes that serve read requests to scale read throughput without slowing down write consensus.
• Data Model (Znodes): ZooKeeper stores small coordination data (up to 1 MB) in memory in a hierarchical tree structure similar to a file system, where each node is called a Znode. Znodes can be:
	• Persistent: Stay in ZooKeeper until explicitly deleted.
	• Ephemeral: Automatically deleted when the client session ends (used for tracking active nodes and leader election).
	• Sequential: Automatically appended with a monotonically increasing 10-digit number for ordering and distributed locks