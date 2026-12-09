19. Data Anomaly Detection with SQL

1. What is Anomaly Detection?
Anomaly detection is the process of identifying unusual or unexpected values in a dataset.

Example:

Suppose normal sales are between ₹1,000 and ₹10,000.
SaleID	Sales
101	    ₹2,000
102	    ₹3,500
103	    ₹4,000
104	    ₹95,000
105	    ₹5,000

Here, ₹95,000 is an unusual value (anomaly).

2. Why is Anomaly Detection important?
- Identify incorrect data.
- Detect fraudulent transactions.
- Find unusual sales patterns.
- Improve data quality.
- Identify unexpected business changes.

3. Types of Anomalies
Type	Meaning	Example
Point anomaly	One unusual value	Sales = ₹95,000
Contextual anomaly	Unusual in a particular situation	High sales during an off-season
Collective anomaly	A group of unusual records	Sudden increase in transactions

4. Statistical Methods

A. Z-score
- Measures how far a value is from the average.
- Uses mean and standard deviation.
- Helps identify unusually high or low values.
- Common threshold: Z-score greater than +2 or less than -2.

B. IQR (Interquartile Range)
- Used to identify outliers in a dataset.
- Divides sorted data into four equal parts.
- Q1 = First quartile (25%).
- Q2 = Median (50%).
- Q3 = Third quartile (75%).
IQR = Q3 − Q1

An outlier is commonly identified when:
- Value is below Q1 − 1.5 × IQR.
- Value is above Q3 + 1.5 × IQR.

5. Important Terms
Term	Meaning
Mean	Average value
Median	Middle value
Standard Deviation	Measures data spread
Outlier	Value significantly different from others
Threshold	Predefined limit
Z-score	Distance from mean in standard deviations
IQR	Difference between Q3 and Q1

6. Anomaly Detection Alerts
Alerts notify users when unusual data is detected.

Examples:
- Email notification when sales exceed ₹50,000.
- Alert when duplicate transactions are detected.
- Dashboard notification when unusual activity occurs.

7. Real-world Applications
- Banking: Detect fraudulent transactions.
- E-commerce: Identify unusual purchasing patterns.
- Healthcare: Identify unusual patient readings.
- Data Engineering: Monitor data quality and unexpected changes.

Key takeaway: Anomaly detection helps data engineers identify unusual records, maintain data quality, and alert businesses about unexpected changes.