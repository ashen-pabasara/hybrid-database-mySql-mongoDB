# Smart Retail Data Optimization System

The hybrid system contains two layers:
1. MySQL (Relational layer)
    - Stores complete, row-level sales data
    - Supports ACID transactions
    - Useful for audits, billing, and detailed reports

2. MongoDB (NoSQL layer)
    - Stores pre-aggregated summaries
    - Optimized for fast analytical queries
    - Supports high read throughput
