13. Handling Hierarchical Data   
Objective: Model and query hierarchical data (e.g., organizational structure).    
  
Steps:    
1. Store hierarchical data (e.g., parent-child relationships).    
2. Use recursive queries (WITH RECURSIVE) to traverse the hierarchy.    
3. Generate reports (e.g., employee reporting structure).    

Tasks:    
- Create recursive queries for hierarchical data traversal.  






---->
A recursive CTE repeatedly executes a query to retrieve parent-child relationships 
until no more matching records are found.

SYNTAX

WITH RECURSIVE cte_name AS (

    -- Anchor query (starting point)

    SELECT ...

    UNION ALL

    -- Recursive query

    SELECT ...
    FROM table_name
    JOIN cte_name ...

)

SELECT * FROM cte_name;