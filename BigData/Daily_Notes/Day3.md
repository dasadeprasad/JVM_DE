--Day3--
#1.What is the command for starting all the Hadoop daemons together?
--> *start-all.sh*

Starts HDFS and YARN services in traditional Hadoop setups. In newer versions, use:
start-dfs.sh
start-yarn.sh


#2.What are the different file formats that can be used in Hadoop?
-->
- Text: Plain text files.
- SequenceFile: Binary key-value format.
- Avro: Row-based data serialization format.
- Parquet: Columnar storage format.
- ORC: Optimized columnar format.
- RCFile: Record Columnar File format.


#3.What is the standard path for Hadoop Sqoop scripts?
-->  $SQOOP_HOME/bin/


#4.What is a Distributed Cache?
-->
Distributed Cache distributes files (JARs, configuration files, lookup data) to worker nodes for use by MapReduce tasks.
Purpose: Avoids repeatedly transferring the same files.


#5.Name the modes in which Hadoop can run.
-->
1. Standalone Mode: Runs locally without HDFS.
2. Pseudo-Distributed Mode: Runs all Hadoop daemons on one machine.
3. Fully Distributed Mode: Runs across multiple machines.


#6.Name the port numbers for NameNode, Task Tracker, and Job Tracker.
-->
-Component-	         -Default Port-
NameNode Web UI	     9870 (Hadoop 3.x)
NameNode RPC	     8020 (commonly used)
JobTracker RPC	     8021 (Hadoop 1.x)
JobTracker Web UI	 50030 (Hadoop 1.x)
TaskTracker Web UI	 50060 (Hadoop 1.x)

Note: TaskTracker does not have one universal fixed RPC port.


#7.Name the different configuration files in Hadoop.
-->
1. core-site.xml: Core Hadoop configurations.
2. hdfs-site.xml: HDFS configurations.
3. mapred-site.xml: MapReduce configurations.
4. yarn-site.xml: YARN configurations.
5. workers: List of worker nodes.


#8. What are the various components of Apache HBase?
-->
1. HMaster: Manages the HBase cluster.
2. RegionServer: Handles read/write requests.
3. ZooKeeper: Coordinates cluster services.
4. Region: Horizontal partition of a table.
5. WAL: Write-Ahead Log for recovery.
6. MemStore: Stores data temporarily in memory.
7. HFile: Stores data permanently on HDFS.


#9.What is the syntax to run a MapReduce program?
-->
hadoop jar <jar-file> <main-class> <input-path> <output-path>
Ex:
hadoop jar wordcount.jar WordCount /input /output


#10. What are the various schedulers in YARN?
-->
1. FIFO Scheduler: Executes jobs in queue order.
2. Capacity Scheduler: Allocates resources based on queue capacity.
3. Fair Scheduler: Distributes resources fairly among application



