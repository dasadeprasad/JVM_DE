#Day 6

#1.what is structure data.
Answer: Structured data is highly organized information that follows a strict, predefined schema (format) and is typically stored in tabular form with rows and columns. Because every field has a fixed data type and length, it is easy to store, query, and analyze using relational databases (RDBMS) and SQL (e.g., employee records, bank transactions, sales tables).


#2.what is unstructure data.
Answer: Unstructured data is information that does not have a predefined data model, schema, or tabular organization. It is heavy on text, media, or raw binary formats, making it difficult to store or query directly in traditional relational databases (e.g., images, audio/video files, PDFs, social media posts, emails, and raw server logs).

#3.How do you convert unstructured data to structured data?
Answer: Converting unstructured data into structured data typically involves an ETL/data processing pipeline using the following methods:
• Parsing & Regex (Regular Expressions): Extracting specific patterns (like dates, IP addresses, or error codes) from raw text or log files.
• Natural Language Processing (NLP): Using text mining, entity recognition, and sentiment analysis to turn free-form text into categorized columns.
• OCR (Optical Character Recognition): Scanning PDFs or images of documents to extract machine-readable text into database fields.
• Metadata Tagging & Feature Extraction: Labeling audio, video, or image files with structured attributes (timestamps, resolutions, object tags) using machine learning models.


#4. Name some of the major organizations globally that use Hadoop?
Answer: Major global organizations that use (or built large-scale data infrastructure on) Hadoop include:
• Yahoo! (one of the earliest creators and largest adopters)
• Meta (Facebook)
• Netflix
• Amazon
• LinkedIn
• Uber
• JPMorgan Chase
• Walmart


#5. What are the real-time industry applications of Hadoop?
Answer: While pure MapReduce is batch-oriented, the broader Hadoop ecosystem (combined with Spark, Kafka, and HBase) powers major industry use cases:
• Financial Services: Fraud detection, credit risk modeling, and algorithmic trading analysis.
• Retail & E-commerce: Personalized product recommendation engines, customer churn prediction, and supply chain optimization.
• Healthcare: Genomic sequencing analysis, patient record aggregation, and disease outbreak tracking.
• Telecommunications: Network failure prediction, call detail record (CDR) analysis, and bandwidth optimization.
• Media & Streaming: Analyzing viewer behavior to recommend shows and optimize content delivery (e.g., Netflix).


#6.Explain the architecture of YARN and how it allocates various resources to applications?
Answer: YARN (Yet Another Resource Negotiator) is Hadoop's resource management and job scheduling layer. Its architecture consists of three main components:
• ResourceManager (RM): The master daemon with two sub-components—the Scheduler (allocates resources based on capacity/queues) and the ApplicationsManager (accepts job submissions and launches the first container).
• NodeManager (NM): The worker daemon on each node that monitors local resources (CPU, RAM), manages containers, and reports node health to the RM.
• ApplicationMaster (AM): A per-application daemon responsible for negotiating resources from the RM and working with NMs to execute and monitor tasks.

How Resource Allocation Works:
1. A client submits an application to the ResourceManager.
2. The RM allocates a Container (a bundle of CPU and RAM) on a worker node and launches the ApplicationMaster inside it.
3. The AM calculates the resources needed for the job and sends resource requests to the RM's Scheduler.
4. The RM grants leases for additional containers across various NodeManagers.
5. The AM communicates directly with those NMs to launch and monitor the application tasks inside the allocated containers.


#7.What is Map Reduce in Hadoop?
Answer: MapReduce is Hadoop's distributed programming model and processing engine designed to process massive datasets in parallel across a cluster of commodity hardware. It breaks a large processing job into two primary phases—Map (filtering and sorting data) and Reduce (aggregating and summarizing results)—moving computation to where the data is stored (data locality).


#8.explain the arch of madreduce?
Answer: MapReduce processes data through a step-by-step distributed pipeline:
1. Input & Input Splits: Raw data in HDFS is divided into logical chunks called Input Splits.
2. Map Phase: Each Input Split is assigned to a Mapper task, which processes records and emits intermediate key-value pairs.
3. Shuffle and Sort Phase: The framework automatically groups all intermediate values by key, sorts them, and transfers them over the network from Mappers to the appropriate Reducers.
4. Reduce Phase: Reducers receive each unique key along with its list of values, perform aggregation/calculation, and emit the final key-value pairs.
5. Output Phase: The final output is written back to HDFS (typically one output file per Reducer


#9 what are mapper?
Answer: Mappers are the first-stage worker tasks in a MapReduce job that process raw input records one by one.
• Function: They read data from an Input Split (via a RecordReader), apply filtering, parsing, or transformation logic, and emit intermediate key-value pairs (<K2, V2>).
• Parallelism: One Mapper runs per Input Split, ideally on the exact same node where the HDFS block resides to avoid network overhead.


#10.what are reducer?
Answer: Reducers are the second-stage worker tasks in a MapReduce job that aggregate the intermediate data produced by Mappers.
• Function: After the Shuffle and Sort phase groups all matching keys together (<K2, list(V2)>), the Reducer iterates through the values for each key to summarize, count, sum, or filter them, writing the final output (<K3, V3>) directly to HDFS.