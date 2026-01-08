# Cloud-Based Data Analysis Pipeline (Docker, AWS-ready)

## 📌 Project Overview
This project demonstrates a cloud-ready data analysis pipeline built using Python and Docker.
The pipeline processes raw retail order data, derives business metrics, and generates
category-level summaries in a reproducible and scalable manner.

The project is designed to run locally, inside Docker containers, and is prepared for
deployment on cloud platforms such as AWS.

---

## 🛠️ Tech Stack
- **Programming:** Python
- **Data Processing:** Pandas
- **Containerization:** Docker
- **Cloud (Design):** AWS S3, EC2 (deployment-ready)
- **Version Control:** Git, GitHub


## 📂 Project Structure

cloud-data-analysis-pipeline/
│
├── data/
│ ├── raw/ # Raw retail dataset
│ └── processed/ # Processed outputs
│
├── src/
│ └── analysis.py # Data processing script
│
├── Dockerfile
├── requirements.txt
└── README.md

## 🔄 Pipeline Workflow
1. **Raw Data Ingestion**
   - Retail order data is read from the raw data directory.

2. **Data Cleaning & Feature Engineering**
   - Standardized column names
   - Converted date fields
   - Derived business metrics such as Sales and Profit

3. **Data Aggregation**
   - Aggregated data at the category level
   - Calculated total sales, total profit, and order counts

4. **Output Generation**
   - Saved processed summary data for downstream analytics or reporting

---

## 🐳 Dockerized Execution
The pipeline is containerized using Docker to ensure consistent execution across environments.

### Build Docker Image

docker build -t retail-analysis-pipeline .

Run Container

docker run --rm retail-analysis-pipeline


☁️ Cloud Deployment (Design)

This pipeline is designed to be deployed on AWS:

- Raw data stored in Amazon S3
- Pipeline executed on Amazon EC2
- Processed outputs stored back to cloud storage

✅ Key Learnings

Designed cloud-ready data pipelines using relative paths
-Handled real-world schema inconsistencies and derived business metrics
-Containerized Python workflows using Docker
-Followed best practices for reproducible data processing

👤 Author
Harsh Walunjkar
📍 Pune, India