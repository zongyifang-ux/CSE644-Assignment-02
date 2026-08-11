# CSE644 Cloud Computing Assignment 02

## Overview

This project demonstrates Docker containerization and Kubernetes deployment concepts for CSE644 Cloud Computing.

The project includes:

- Nginx Docker container
- Python web application container
- HAProxy edge component
- Kubernetes Deployments and Services
- ClusterIP Service
- NodePort Service
- LoadBalancer Service
- Kubernetes Ingress
- Persistent Volume Claim (PVC)
- Persistent storage verification
- ConfigMap and Secret
- Readiness and Liveness probes
- Kubernetes Service Discovery

## Docker

The `docker` directory contains Docker configurations for:

### Nginx
A custom Nginx container serving a simple CSE644 webpage.

### Python Web Server
A Python-based web application running on port 8888.

### HAProxy
HAProxy is configured as an edge component that forwards HTTP traffic to the Nginx Kubernetes Service.

## Kubernetes

The `kubernetes` directory contains Kubernetes manifests and configurations used in this assignment.

### Deployments
- Nginx deployment with multiple replicas
- Python application deployment
- HAProxy deployment

### Service Discovery
HAProxy connects to the Nginx application using the Kubernetes service name rather than individual Pod IP addresses.

This allows Kubernetes to automatically update backend endpoints when Pods are replaced.

### Service Access Methods
The project demonstrates:

1. ClusterIP
2. NodePort
3. LoadBalancer
4. Ingress

### Persistent Storage
A PersistentVolumeClaim is used to provide persistent storage.

Persistence was verified by:
1. Writing data from one Pod
2. Deleting the Pod
3. Creating a new Pod using the same PVC
4. Reading the original data successfully

### ConfigMap and Secret
A ConfigMap is used to provide application configuration.

A Kubernetes Secret is injected into the application without exposing the secret value in application output.

### Health Checks
The Python workload includes:

- Readiness Probe
- Liveness Probe

Both probes use TCP port 8888.

## Technologies

- Docker
- Kubernetes
- Docker Desktop Kubernetes
- Nginx
- Python
- HAProxy

## Author

Gary Fang

CSE644 Cloud Computing

## Prerequisites

The following software is required:

- Docker Desktop
- Docker Desktop Kubernetes
- kubectl
- Git

The local Kubernetes environment used for this assignment is Docker Desktop Kubernetes.

## Local Image Loading

Docker Desktop Kubernetes is used as the local Kubernetes platform. Local Docker images are available to the Docker Desktop Kubernetes environment without requiring a public container registry.

The application images are built locally using Docker before deploying the Kubernetes resources.

## Deployment

Apply the Kubernetes resources using:

kubectl apply -f kubernetes/

Verify the workloads using:

kubectl get pods
kubectl get deployments
kubectl get services
kubectl get ingress
kubectl get pvc

## Validation

The deployment can be validated with the following commands:

kubectl get pods
kubectl get services

Internal Kubernetes service discovery can be tested from the curl-test Pod.

The project demonstrates:

- Multiple Nginx application instances
- Python application running on port 8888
- Kubernetes internal service discovery
- HAProxy proxying through a Kubernetes Service
- ClusterIP
- NodePort
- LoadBalancer
- Ingress
- Persistent storage
- ConfigMap and Secret
- Readiness and liveness probes

## Kubernetes Secret Security

Kubernetes Secrets are not encrypted by default in the API server's underlying data store.

In a production Kubernetes environment, sensitive information should be protected using encryption at rest and least-privilege access controls.

The Secret used in this assignment contains only a dummy value. The actual Secret value is not displayed in application responses, screenshots, logs, or source control.

## Health Checks

The Python application uses readiness and liveness probes on TCP port 8888.

The readiness probe determines whether the application is ready to receive traffic.

The liveness probe determines whether the application is still running correctly and should be restarted if it becomes unhealthy.

## Cleanup

The Kubernetes resources can be removed using kubectl delete commands.

Example:

kubectl delete -f kubernetes/

Additional test workloads and services can be removed individually when necessary.

## Evidence

Focused screenshots and command output demonstrating the required Kubernetes functionality are included in the evidence directory.
