2. Building a Data Warehouse with Star Schema    
Objective: Design and implement a data warehouse for efficient reporting using a star schema.    

Steps:    
1. Design the schema with fact and dimension tables (e.g., sales fact table, product dimension).    
2. Create the schema in MySQL (use foreign keys to link dimension tables to the fact table).    
3. Load transactional data into the fact table and descriptive data into the dimension tables.     

Tasks:    - Create normalized dimension tables for time, region, product, etc.  
          - Design and implement the fact table for storing transactional data.    
          - Handle Slowly Changing Dimensions (SCD) to track historical changes