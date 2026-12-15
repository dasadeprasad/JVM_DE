#Day 1

1.What is Big Data?

Big Data refers to extremely large and complex datasets that cannot be easily stored, processed or analyzed using traditional database systems.
Example: Social media data, banking transactions, e-commerce purchases and YouTube videos.


2.Are Hadoop and Big Data co-related?
Yes, Hadoop and Big Data are closely related.
- Big Data: Refers to huge volumes of complex data.
- Hadoop: An open-source framework used to store and process Big Data across multiple computers.
Example: Amazon can use Hadoop to process millions of customer transactions.


3.Why is Hadoop used in Big Data analytics?
Hadoop is used because it provides:
1. Distributed storage of large datasets.
2. Parallel data processing.
3. Fault tolerance.
4. Scalability by adding more machines.
5. Cost-effective data processing.
6. Support for structured, semi-structured and unstructured data.


4.Name some of the important tools useful for Big Data analytics.
Tool	      Purpose
Hadoop	    Distributed data storage and processing
HDFS	    Stores large datasets
MapReduce	Processes large datasets
YARN	    Resource management
Hive	    SQL-based data querying
Pig	Data    transformation
HBase	    NoSQL database
Spark	    Fast data processing
Kafka	    Real-time data streaming
Sqoop	    Transfers data between RDBMS and Hadoop
Flume	    Collects log data


5.What are the five ‘V’s of Big Data?
The five V's describe the major characteristics of Big Data.

1. Volume: Huge amount of data.
- Example: Millions of customer transactions.
2. Velocity: Speed at which data is generated and processed.
- Example: Live stock market updates.
3. Variety: Different types of data.
- Example: Images, videos, text and tables.
4. Veracity: Accuracy and reliability of data.
- Example: Identifying duplicate or incorrect records.
5. Value: Useful information obtained from data.
- Example: Analyzing customer buying behavior.


6.What is the Hadoop Ecosystem?
The Hadoop Ecosystem is a collection of tools and technologies used to store, process, manage and analyze Big Data.

Important components:
Component	 Function
HDFS	    Distributed file storage
MapReduce	Distributed data processing
YARN	    Resource management
Hive	    SQL-based querying
Pig	Data    processing
HBase	    NoSQL database
Sqoop	    Database data transfer
Flume	    Log data collection
Oozie	    Workflow scheduling


7.What is Hadoop Streaming?
Hadoop Streaming is a utility that allows developers to create and execute MapReduce programs using languages other than Java, such as Python, Perl and Ruby.
- Mapper reads input through standard input.
- Reducer processes mapper output.
- Results are written through standard output.
Example: Implementing a Word Count program using Python instead of Java.


8. How is Hadoop different from other parallel computing systems?
Hadoop:--	
Designed for Big Data	
Uses distributed storage (HDFS)	
Runs on commodity hardware	
Provides fault tolerance	
Supports data locality	
Mainly supports batch processing through MapReduce	

Traditional Parallel Computing:--
Often designed for smaller datasets
May use centralized storage
May require specialized hardware
Depends on system architecture
Data may need to move across machines
May support different processing models


9.Can you list the limitations of Hadoop?
1. High Latency: Not suitable for instant data processing.
2. Small Files Problem: HDFS is inefficient with millions of small files.
3. Complexity: Requires technical knowledge to manage.
4. Security: Security configuration can be complex.
5. Real-Time Processing: Traditional MapReduce is not suitable for real-time analytics.
6. Processing Speed: Disk-based processing can be slower than in-memory tools like Spark.
7. Not a Database: Hadoop HDFS cannot directly replace a relational database like MySQL.