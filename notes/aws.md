## AWS Friday Lab Instructions

Before running the AWS notebooks:

1. Create an S3 bucket for storing training data and outputs.
2. Create an IAM role with SageMaker permissions.
3. Build a Docker image (if using custom container) and push to ECR.
4. Set environment variables for bucket, role, and region in the notebook.

The Friday notebooks reuse your local ETL and preprocessing pipelines, and demonstrate AWS cloud integration.
