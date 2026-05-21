#!/bin/bash

# Exit immediately if any command fails
set -e

echo "--- 1. Building the Docker image locally ---"
sudo docker build -t churn-prediction-api:latest .

echo "--- 2. Loading image into Minikube ---"
minikube image load churn-prediction-api:latest

echo "--- 3. Applying Kubernetes resources ---"
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml

echo "--- 4. Restarting deployment to ensure image update ---"
kubectl rollout restart deployment churn-prediction-api

echo "--- DONE! Your project is being deployed. ---"
echo "Run 'kubectl get pods' to watch it start."
echo "Run 'minikube service churn-prediction-service' to open it in your browser."
