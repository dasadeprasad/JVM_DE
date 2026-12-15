Day4
#1. Explain the difference among NameNode, Checkpoint NameNode, and Backup Node
-->
NameNode: Manages HDFS metadata, including file names, permissions, and block locations.
Checkpoint Node: Periodically merges FsImage and EditLog to create an updated checkpoint.
Backup Node: Maintains an in-memory copy of filesystem metadata and provides checkpoint functionality.
Remember: Checkpoint Node and Backup Node are not the same as Standby NameNode in Hadoop 2.


#2.What are the most common input formats in Hadoop?
-->
InputFormat determines how input data is divided into input splits and read by Mapp.

1.TextInputFormat --> Reads data line by line (default).
2.KeyValueTextInputFormat --> Reads each line as key-value pairs.
3.SequenceFileInputFormat -->Reads binary key-value data.
4.NLineInputFormat-->Sends a fixed number of lines to each Mapper.
5.CombineTextInputFormat->Combines small files into larger input splits.
6.DBInputFormat -->	Reads data from relational databases.

Input file:101,Aditya,5000
Mapper receives:
Key: 0
Value: 101,Aditya,5000



#3.What are the most common output formats in Hadoop?
--> OutputFormat determines how Mapper or Reducer output is written to storage.

TextOutputFormat -->    	Writes output as plain text (default).
SequenceFileOutputFormat-->	Writes binary key-value pairs.
MapFileOutputFormat -->	    Writes output in MapFile format.
DBOutputFormat-->	        Writes output into relational databases.
NullOutputFormat-->	        Produces no output files.



#4.Explain Hadoop Architecture.
-->Hadoop follows a master-slave architecture.

1. HDFS (Hadoop Distributed File System)
- Stores large datasets across multiple machines.
- NameNode manages metadata.
- DataNodes store actual data blocks.
- Provides fault tolerance through replication.

2. YARN (Yet Another Resource Negotiator)
- Manages cluster resources.
- Allocates CPU and memory.
- Schedules applications.

3. MapReduce
Processes large datasets in parallel.

It has two major phases:
- Map: Processes input data and generates key-value pairs.
- Reduce: Aggregates and processes intermediate results.

4. Hadoop Common
Provides common libraries and utilities required by Hadoop modules.



#5.Can you explain some of the important features of Hadoop.
-->
1. Open Source: Freely available framework.
2. Distributed Storage: Stores data across multiple machines.
3. Scalability: Easily adds more machines to the cluster.
4. Fault Tolerance: Replicates data to handle machine failures.
5. High Availability: Supports NameNode failover.
6. Cost Effective: Can run on commodity hardware.
7. Data Locality: Moves computation closer to where data is stored.
8. High Throughput: Processes large volumes of data in parallel.
9. Flexible: Handles structured, semi-structured, and unstructured data.



#6.What are the various steps involved in deploying a Big Data solution?
-->
Step 1: Identify Business Requirements
Understand what problem needs to be solved.

Example: Analyze customer purchasing behavior.

Step 2: Data Collection
Collect data from different sources:
- CSV files
- APIs
- Databases
- Application logs
- IoT devices

Step 3: Data Ingestion
Transfer data into the Big Data platform.
Tools: Kafka, Sqoop, Flume.

Step 4: Data Storage
Store large datasets in distributed storage.
Tools: HDFS, Amazon S3.

Step 5: Data Processing
Clean, transform, and process data.
Tools: MapReduce, Spark, Hive.

Step 6: Data Analysis
Analyze processed data to identify patterns and trends.
Tools: Hive, Spark SQL.

Step 7: Data Visualization
Present results using dashboards and reports.
Tools: Power BI, Tableau.

Step 8: Monitoring and Maintenance
Monitor performance, data quality, security, and failures.


#7.Why does Hive not store metadata in HDFS?
-->
Hive stores its metadata in a relational database called the Metastore, rather than directly in HDFS.

Common Metastore databases:
- MySQL
- PostgreSQL
- Derby

Reasons:
1. Metadata requires fast querying and updating.
2. Relational databases support structured metadata management.
3. Metadata includes table names, column names, data types, partitions, and storage locations.
4. HDFS is designed primarily for storing large files, not managing metadata through frequent database queries.
5. A centralized Metastore allows multiple Hive users and services to access metadata.

Metadata goes into the Metastore database, while actual employee records are stored in HDFS.
Remember: Hive Metastore stores metadata; HDFS stores actual data.

#8.Define Active and Passive Namenodes.
-->Active and Passive NameNodes are part of HDFS High Availability (HA) architecture.

Active NameNode:
- Handles all client requests.
- Manages HDFS namespace.
- Maintains filesystem metadata.
- Coordinates DataNodes.

Passive (Standby) NameNode:
- Maintains an up-to-date copy of metadata.
- Continuously receives edit information.
- Does not normally handle client requests.
- Takes over if the Active NameNode fails.

Example:
Suppose Active NameNode crashes.
1. Standby NameNode detects the failure.
2. Failover process starts.
3. Standby becomes Active.
4. HDFS operations continue with minimal interruption.
Important: Hadoop HA commonly uses JournalNodes to share edit logs between Active and Standby NameNodes.


#9.Explain Hadoop 2Architecture.
-->
Hadoop 2 introduced YARN (Yet Another Resource Negotiator) to improve resource management and support multiple processing frameworks.

1. HDFS
- Distributed storage system.
- NameNode manages metadata.
- DataNodes store actual data.
- Supports Active and Standby NameNodes for High Availability(HA).

2. YARN
Manages cluster resources and application scheduling.

-Component-	            -Responsibility-
ResourceManager	        Manages cluster resources.
NodeManager	            Manages resources on individual nodes.
ApplicationMaster	    Manages execution of a particular application.
Container	            Provides resources such as CPU and memory for  
                        tasks.


3. MapReduce
- Processes large datasets.
- Uses Map and Reduce tasks.
- Runs on top of YARN.

4. Hadoop Common
Provides shared libraries and utilities.

Hadoop 1 vs Hadoop 2
Feature   	               Hadoop 1   	      Hadoop 2
Resource management	       JobTracker	       YARN
Task management            TaskTracker	       NodeManager
NameNode HA	               Not supported	   Supported
Scalability	               Limited	           Improved
Processing	               Mainly MapReduce	   Multiple        
                                               processingframeworks
Resource utilization    	Less flexible	    More flexible
Architecture	            JobTracker-based	YARN-based