#Day5

#1.What happens when multiple clients try to write on the same HDFS file?
Answer: HDFS follows a Single-Writer, Multiple-Reader model and does not support concurrent writes to the same file. When the first client opens a file to write, the NameNode grants it an exclusive write lease. If another client attempts to write to the same file simultaneously, the NameNode blocks the request and throws an AlreadyBeingCreatedException until the first client closes the file and releases the lease.

#2.Name various Hadoop and YARN daemons.expain in brief?
Answer:
• HDFS Daemons (Storage):
	• NameNode: Master daemon that manages the file system namespace and stores metadata (file names, permissions, block locations) in RAM.
	• DataNode: Worker daemon that stores actual data blocks on local disks and serves read/write requests from clients.
	• Secondary NameNode: Helper daemon that periodically merges the fsimage and edits log to create checkpoints and prevent the edits log from growing too large.
• YARN Daemons (Resource Management & Processing):
	• ResourceManager: Master daemon that allocates cluster computing resources (CPU and memory) among running applications.
	• NodeManager: Worker daemon running on each node that launches containers, monitors resource usage, and reports to the ResourceManager.
	• ApplicationMaster: Per-application daemon that negotiates resources from the ResourceManager and coordinates task execution with NodeManagers.


#3.What is a block in Hadoop Distributed File System (HDFS)?
Answer: A block is the minimum continuous unit of data that HDFS can read or write. By default, an HDFS block size is 128 MB (or 256 MB in modern distributions). Large files are split into block-sized chunks distributed across DataNodes, while files smaller than 128 MB occupy only their actual size on the physical disk.


#4.Define Active and Passive Namenodes.
Answer: Used in HDFS High Availability (HA) clusters to prevent a single point of failure:
• Active NameNode: Handles all live client operations (reads, writes, and metadata modifications) and logs every state change to shared storage (JournalNodes).
• Passive (Standby) NameNode: Continuously reads updates from the shared storage to stay synchronized with the Active NameNode, allowing it to take over immediately if the Active NameNode fails.


#5. How will you define checkpoints?
Answer: A checkpoint is the process of taking the current file system snapshot (fsimage) and the transaction log (edits file), merging them into a single updated fsimage, and clearing the edits log. This keeps the edits log from consuming excessive disk space and reduces NameNode startup time during a restart.

#6. What are the major differences between “HDFS Block” and “Input Split”?
• Physical vs. Logical: An HDFS Block is a physical chunk of data stored on disk, whereas an Input Split is a logical representation of data used during MapReduce/Spark processing.
• Record Boundaries: An HDFS Block does not respect record boundaries (it can split a line of text in half), whereas an Input Split respects record boundaries so complete records are processed.
• Role: Blocks are used for distributed storage and replication; Input Splits determine the number of Mappers launched for a job (1 Input Split = 1 Mapper).

#7. What is the default replication factor in HDFS?
Answer: The default replication factor in HDFS is 3. Every data block is replicated across three different DataNodes (typically two on the same rack and one on a separate rack) to ensure fault tolerance.

#8. How can you restart NameNode and all the daemons in Hadoop?
Answer:
>To restart only the NameNode:bash
hdfs --daemon stop namenode
hdfs --daemon start namenode

>To restart all HDFS and YARN daemons:
stop-dfs.sh
stop-yarn.sh
start-dfs.sh
start-yarn.sh


#9.data node failure?
Answer: DataNodes send a heartbeat signal to the NameNode every 3 seconds. If the NameNode does not receive a heartbeat for 10 minutes, it marks the DataNode as dead, stops routing I/O to it, and instructs healthy DataNodes holding replicas of the lost blocks to re-replicate them onto other nodes until the replication factor of 3 is restored.

#10.name node failure?

Answer:
• Without High Availability: The entire cluster becomes inaccessible because the metadata map is lost. An administrator must manually restart the NameNode or recover it using the latest fsimage and edits backup from the Secondary NameNode or shared NFS storage.
• With High Availability: ZooKeeper detects the Active NameNode failure within seconds and automatically triggers a failover, promoting the Passive (Standby) NameNode to Active without data loss or manual intervention