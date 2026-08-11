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
