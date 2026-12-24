--     Day 7 -- 

#1.What are the different components of Hive query processors?
Answer: The Apache Hive query processor (and core architecture) translates HiveQL into executable jobs using the following components:
• Driver: Manages the query lifecycle, creates session handles, and exposes JDBC/ODBC execution APIs.
• Parser: Checks HiveQL syntax and converts the query string into an Abstract Syntax Tree (parse tree).
• Semantic Analyzer: Validates table/column names and data types against the Metastore, converting the parse tree into an internal query representation.
• Logical Plan Generator: Builds a tree of logical operators (joins, filters, aggregations) from the internal representation.
• Optimizer: Rewrites and improves the logical plan for efficiency (such as predicate pushdown and join reordering).
• Physical Plan / Query Plan Generator: Converts the optimized logical plan into physical tasks (a Directed Acyclic Graph of MapReduce, Tez, or Spark jobs).
• Execution Engine: Executes the physical plan stages in dependency order across the Hadoop cluster



#2.What are the commands to restart NameNode and all the daemons in Hadoop?

Restart only the NameNode:
bash
hdfs --daemon stop namenode
hdfs --daemon start namenode

Restart all HDFS and YARN daemons:
bash
stop-dfs.sh
stop-yarn.sh
start-dfs.sh
start-yarn.sh



#3.Can you name the default file formats for importing data using Apache Sqoop?
Answer: The default file format in Apache Sqoop is Delimited Text File Format (--as-textfile),
which writes records as plain, human-readable text separated by delimiters (commas by default).
Sqoop also supports binary formats like SequenceFile (--as-sequencefile),
Avro (--as-avrodatafile), and Parquet (--as-parquetfile).



#4. What is the difference between relational database and HBase?
Answer:
Feature	Relational Database (RDBMS)	Apache HBase
Data Layout	Row-oriented (stores full rows together).	Column-family oriented (stores data by column families).
Schema	Strict, static schema defined upfront.	Dynamic, schema-less (columns can be added on the fly).
Scalability	Primarily vertical (scaling up a single server).	Horizontal (scales out across commodity nodes).
Query Language	Standard SQL with complex joins and transactions.	NoSQL API (get, put, scan); no native SQL or joins.
Best Use Case	Structured transactional workloads (OLTP).	Sparse, massive-scale real-time read/write big data.



#5.What is the jps command used for?
Answer: jps (Java Virtual Machine Process Status Tool) is a command-line utility used in Hadoop to check which Java processes (daemons) are actively running on a node along with their Process IDs (PIDs). Running jps verifies whether daemons like NameNode, DataNode, SecondaryNameNode, ResourceManager, and NodeManager have started properly.



#6.What are the core methods of a reducer?
Answer: A Hadoop Reducer class has three core lifecycle methods:
• setup(Context context): Called once at the very beginning of the Reducer task to initialize resources, read configuration parameters, or load distributed cache files.
• reduce(KEYIN key, Iterable <VALUEIN> values, Context context): The core processing method, called once for each unique intermediate key and its grouped list of values to perform aggregation and write final outputs.
• cleanup(Context context): Called once at the very end of the Reducer task to close connections, flush buffers, and release temporary resources.



#7.What is the default file size of an HDFS data block?
Answer: The default size of an HDFS data block is 128 MB 
(configurable via the dfs.blocksize property in hdfs-site.xml).



#8.default size of hadoop 1,hadoop2
Answer:
• Hadoop 1.x: 64 MB
• Hadoop 2.x (and 3.x): 128 MB



#9.What is speculative execution in Hadoop?
Answer: Speculative execution is a fault-tolerance and performance optimization feature where Hadoop monitors running tasks and detects any slow-running ("straggler") tasks caused by hardware degradation or network bottlenecks. Instead of waiting for the slow task to finish, the framework launches an identical backup (speculative) copy of that task on another node, accepts the output from whichever instance finishes first, and kills the slower duplicate.



#10.How does Sqoop import or export data between HDFS and RDBMS?
Answer: Sqoop connects to an RDBMS using JDBC drivers and translates data transfers into parallel Map-only MapReduce jobs (no Reducers are used):
• Sqoop Import (RDBMS \(\rightarrow \) HDFS): Sqoop queries the database metadata, splits the table rows across multiple Mappers (usually 4 by default, divided by the primary key or --split-by column), and each Mapper reads its slice via SELECT queries and writes the records in parallel to HDFS.
• Sqoop Export (HDFS \(\rightarrow \) RDBMS): Sqoop reads files from HDFS in parallel using multiple Mappers, converts each line into records, and executes batch INSERT or UPDATE statements against the target RDBMS table.