
#!/bin/bash
echo "Launching SageMaker training job..."
# Replace with real values later
aws sagemaker create-training-job --region us-east-1           --training-job-name ml-advent-demo           --algorithm-specification TrainingImage=123456789012.dkr.ecr.us-east-1.amazonaws.com/ml-advent:latest,TrainingInputMode=File           --role-arn arn:aws:iam::123456789012:role/SageMakerRole           --resource-config '{"InstanceType":"ml.m5.large","InstanceCount":1,"VolumeSizeInGB":30}'
