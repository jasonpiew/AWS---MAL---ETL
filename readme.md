# AWS MAL ETL Pipeline - Step-by-Step Guide

## Overview
This guide walks you through creating a complete ETL pipeline using AWS services to fetch data from the MyAnimeList (MAL) API, transform it into a star schema, and make it queryable using AWS Athena.

## Prerequisites
- AWS Account with appropriate permissions
- Basic understanding of AWS services (CloudFormation, Lambda, S3, Glue, Athena)
- Python knowledge for Lambda functions

## Step-by-Step Implementation

### Step 1: Infrastructure Setup with CloudFormation
Create the YAML file that uses CloudFormation to provision all necessary AWS resources automatically, eliminating the need for manual resource creation.

![CloudFormation Stack Creation](images/4.1%20CloudFormation.png)

**What this accomplishes:**
- Automates infrastructure provisioning
- Ensures consistent resource configuration
- Reduces manual errors and setup time

### Step 2: Verify Resource Creation
After CloudFormation deployment completes, verify that all resources have been created successfully in the AWS Console Resources tab.

**Key resources to verify:**
- S3 buckets for data storage
- Lambda functions for data processing
- IAM roles with appropriate permissions
- Glue crawlers and databases

### Step 3: Test Lambda Function with Simple JSON
Before implementing the full MAL API integration, test the Lambda function with a simple JSON payload to ensure proper S3 connectivity and IAM permissions.

![Lambda Function Testing](images/4.2%20Lambdas%20Function%20Testing.png)

![Lambda Function Applied to S3](images/4.3%20Lambdas%20function%20applied%20to%20S3.png)

![Lambda Function Result](images/4.4%20Lambdas%20Function%20Result.png)



### Step 4: Implement MAL API Integration
Now that basic functionality is confirmed, implement the Lambda function to fetch data from the MAL API using the Yukon API endpoint.

### Step 5: Add Required Libraries
Since the function requires the `requests` library, add Lambda layers to ensure all necessary dependencies are available in the execution environment.

![Adding Custom Libraries](images/4.5%20adding%20custom%20libraries.png)

**Library management:**
- Create Lambda layers for external dependencies
- Ensure compatibility with the Lambda runtime
- Test library imports before deployment

### Step 6: Validate JSON Data Structure
Verify that the MAL API returns the expected JSON structure with all required fields for your analysis.

![MAL JSON Results](images/4.6%20MAL%20Json%20Results.png)

**Data validation:**
- Check JSON structure and nesting
- Verify data completeness
- Identify fields for star schema transformation

### Step 7: Create AWS Glue Crawler
Use AWS Glue to create a crawler that will automatically discover and catalog the JSON schema from your S3 bucket.

![MAL JSON AWS Glue Crawl Result](images/4.7%20Mal%20Json%20AWS%20Glue%20Crawl%20Result.png)

**Crawler configuration:**
- Define S3 bucket location
- Set appropriate data classification
- Configure crawler schedule if needed

**Note:** AWS Glue may not parse deeply nested JSON structures optimally, often returning a single large array. This is expected behavior and will be addressed in the ETL transformation step.

### Step 8: ETL Transformation with Glue Notebook
Use AWS Glue Notebook to perform ETL transformations, converting the nested JSON into a proper star schema and saving the results in Parquet format for optimal query performance.

![Star Schema Notebook Running](images/4.8%20Star%20Schema%20Notebook%20Running.png)

**ETL process includes:**
- Flattening nested JSON structures
- Creating dimension and fact tables
- Implementing proper data types
- Optimizing for analytical queries

### Step 9: Validate Transformed Data
After ETL completion, validate the transformed data in the S3 bucket and run the Glue crawler again to update the schema catalog with the new Parquet files.

### Step 10: Query with AWS Athena
Create and execute queries using AWS Athena to analyze your transformed data. The serverless nature of Athena makes it perfect for ad-hoc analysis.

![Query Results using Athena](images/4.9%20Query%20Results%20using%20Athena.png)

**Athena setup:**
- Expand Glue data source
- Navigate to your database
- Access the newly created tables

### Step 11: Review Final Schema
Examine the final table structure to understand the relationships and optimize your queries.

![Table Format Schema](images/4.10%20Table%20Format%20Schema.png)

## 🎉 Congratulations!
You have successfully created a complete ETL pipeline using AWS services, from data ingestion to analytical querying.

## Future Enhancements
Consider implementing these improvements for a production-ready pipeline:

### Data Quality & Monitoring
- **Data Quality Checking**: Implement validation rules and data quality metrics
- **Error Handling**: Add comprehensive error handling and retry mechanisms
- **Monitoring**: Set up CloudWatch alarms for pipeline failures

### Performance Optimization
- **Partitioning**: Implement table partitioning for better query performance
- **Incremental Processing**: Add incremental data loading capabilities
- **Caching**: Implement query result caching for frequently accessed data

### Security & Compliance
- **Data Encryption**: Enable encryption at rest and in transit
- **Access Control**: Implement fine-grained access controls
- **Audit Logging**: Add comprehensive audit trails
