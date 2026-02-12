🚀 AI-Driven Self-Healing Cloud Infrastructure

📌 Project Overview

This project demonstrates a production-grade, AI-driven self-healing cloud infrastructure built on AWS using Infrastructure as Code and Kubernetes.

The system automatically:

•	Deploys containerized applications

•	Detects application failures

•	Restarts unhealthy workloads

•	Auto-scales based on CPU usage

•	Monitors cluster health in real time

This project showcases advanced DevOps + Cloud Engineering concepts using real-world tools.
________________________________________
🏗 System Architecture

<img width="1024" height="782" alt="image" src="https://github.com/user-attachments/assets/46aac310-38a0-4729-b491-4ad1f2fb756c" />
<img width="1402" height="882" alt="image" src="https://github.com/user-attachments/assets/a893cde7-3899-4790-8519-5cd146b2296f" />
<img width="800" height="754" alt="image" src="https://github.com/user-attachments/assets/ae3ae2c0-8bf1-4cb3-bb2c-4f519e42a95f" />
<img width="960" height="528" alt="image" src="https://github.com/user-attachments/assets/17a53db2-ea64-4972-8935-e6e3613dfde2" />

 
🔧 Tech Stack

•	☁ Amazon Elastic Kubernetes Service

•	🐳 Docker

•	📦 Amazon Elastic Container Registry

•	🛠 Terraform

•	☸ Kubernetes

•	📊 Prometheus

•	📈 Grafana

•	⚙ Helm

•	🤖 Python-based AI Failure Detection Engine
________________________________________

🔁 Self-Healing Features

Feature	Description

Pod Auto-Restart	Kubernetes automatically restarts failed containers

Crash Detection	AI engine detects CrashLoopBackOff state

Auto Deployment Restart	Automatically restarts unhealthy deployments

Horizontal Pod Autoscaler	Scales from 1 → 3 replicas based on CPU

Real-Time Monitoring	Prometheus collects metrics

Dashboard Visualization	Grafana visualizes cluster health
________________________________________

⚡ Infrastructure Automation (Terraform)

•	VPC creation

•	Public & Private Subnets

•	NAT Gateway

•	Managed EKS Cluster

•	Node Group Scaling

•	IAM Role Integration

•	Remote Terraform State (S3 Backend)
________________________________________

📊 Monitoring Stack

Implemented using kube-prometheus-stack:

•	Node CPU Usage

•	Memory Consumption

•	Pod Resource Usage

•	Cluster Metrics

•	Alerting Support
________________________________________

🧪 Auto Scaling Demonstration

Under load testing:

Replica scaling:
1 → 2 → 3 Pods

Triggered when CPU usage exceeds 50% threshold.
________________________________________

🤖 AI Failure Detection Engine

Custom Python engine continuously monitors Kubernetes cluster state.

It automatically:

•	Detects CrashLoopBackOff pods

•	Restarts affected deployments

•	Ensures high availability

This simulates intelligent infrastructure automation.
________________________________________

🛡 Security Implementation

•	IAM-based EKS authentication

•	Role-based access control

•	Secure Amazon ECR authentication

•	Encrypted Terraform backend
________________________________________

💰 Cost Optimization

•	Free-tier optimized infrastructure

•	Resource limits defined

•	Controlled autoscaling boundaries

•	Efficient node utilization
________________________________________

📁 Repository Structure

ai-self-healing-cloud/

│

├── app/                  # Flask application

├── terraform/            # Infrastructure as Code

├── k8s/                  # Kubernetes manifests

├── ai-engine/            # Failure detection engine

├── docs/                 # Architecture documentation

├── screenshots/          # Monitoring & scaling images

│

├── README.md

├── ARCHITECTURE.md

└── .gitignore
________________________________________

🧠 DevOps Concepts Demonstrated

•	Infrastructure as Code

•	Kubernetes Self-Healing

•	Observability & Monitoring

•	Horizontal Pod Autoscaling

•	Cloud-native Deployment

•	Automated Failure Recovery

•	Production-ready Git structure

