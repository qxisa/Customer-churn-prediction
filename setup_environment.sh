#!/bin/bash

# Exit on any failure
set -e

echo "--- [1/6] Verifying Virtualization (SVM/AMD-V) ---"
if ! grep -qE 'svm|vmx' /proc/cpuinfo; then
    echo "ERROR: Virtualization (SVM/AMD-V) is NOT enabled in BIOS."
    echo "Please restart, enter BIOS (F2), and enable SVM Mode."
    exit 1
fi
echo "Virtualization detected. Proceeding..."

echo "--- [2/6] Ensuring Docker is installed and running ---"
if ! command -v docker &> /dev/null; then
    sudo apt update && sudo apt install -y docker.io
fi
sudo systemctl enable --now docker

echo "--- [3/6] Fixing Docker Permissions ---"
# Add user to docker group if not already present
if ! groups $USER | grep -q "\bdocker\b"; then
    sudo usermod -aG docker $USER
    echo "Added user to docker group. Note: Changes will take effect in a new shell or after newgrp."
fi

echo "--- [4/6] Handling KVM/VirtualBox Conflicts ---"
# Unload KVM modules if present to allow Docker driver to run cleanly
if lsmod | grep -q kvm; then
    echo "KVM modules detected. Ensuring they don't block environment..."
    # Note: KVM is generally fine with the Docker driver, 
    # but we unload to ensure a clean slate for Minikube
    sudo modprobe -r kvm_amd || true
    sudo modprobe -r kvm || true
fi

echo "--- [5/6] Resetting Minikube to Docker Driver ---"
minikube delete --all || true
minikube start --driver=docker --memory=4096 --cpus=2

echo "--- [6/6] Verifying Node Readiness ---"
echo "Waiting for Minikube to be Ready..."
kubectl wait --for=condition=Ready nodes/minikube --timeout=120s

echo "--------------------------------------------------------"
echo "SUCCESS: Environment is ready."
kubectl get nodes
echo "Run './deploy.sh' to deploy your Churn Prediction API."
echo "--------------------------------------------------------"
