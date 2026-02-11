🚀 AI-Driven Self-Healing Cloud Infrastructure
📌 Project Overview
This project demonstrates a production-grade, AI-driven self-healing cloud infrastructure deployed on AWS EKS using Infrastructure as Code (Terraform), Kubernetes, Docker, Prometheus, and Grafana.
The system automatically:
•	Deploys containerized applications on AWS EKS
•	Detects application failures
•	Automatically restarts unhealthy workloads
•	Scales pods based on CPU usage
•	Monitors cluster and application health in real time
________________________________________
🏗 Architecture
Core Flow:
User → AWS LoadBalancer → Kubernetes Deployment → Pods
Monitoring → Prometheus → Grafana
AI Engine → Kubernetes API → Automated Recovery
Terraform → AWS Infrastructure Provisioning
________________________________________
🛠 Tech Stack
•	☁ AWS (EKS, EC2, IAM, VPC, S3)
•	🛠 Terraform (Infrastructure as Code)
•	☸ Kubernetes (Container Orchestration)
•	🐳 Docker (Containerization)
•	📦 Amazon ECR (Container Registry)
•	📊 Prometheus (Monitoring)
•	📈 Grafana (Visualization)
•	🤖 Python (AI Failure Detection Engine)
•	⚙ Helm (Kubernetes Package Manager)
________________________________________
🔁 Self-Healing Mechanisms
Feature	Implementation
Pod Auto-Restart	Kubernetes built-in self-healing
Deployment Restart	AI failure detection script
Horizontal Scaling	HPA (50% CPU threshold)
Real-Time Monitoring	Prometheus metrics
Visualization	Grafana dashboards
________________________________________
⚡ Infrastructure Automation
Provisioned using Terraform:
•	VPC with public & private subnets
•	NAT Gateway
•	Managed EKS Cluster
•	Managed Node Group
•	IAM role-based authentication
•	Remote Terraform state (S3 backend)
________________________________________
📊 Monitoring & Observability
•	kube-prometheus-stack
•	Node CPU & Memory usage
•	Pod resource consumption
•	Cluster health overview
•	Real-time metrics dashboards
________________________________________
🧪 Auto-Scaling Demonstration
Using Horizontal Pod Autoscaler:
•	Minimum replicas: 1
•	Maximum replicas: 3
•	CPU target utilization: 50%
Load testing automatically scales pods:
1 → 2 → 3 replicas
________________________________________
🤖 AI Failure Detection Engine
Custom Python engine monitors cluster health and:
•	Detects CrashLoopBackOff states
•	Automatically restarts deployments
•	Maintains service availability
________________________________________
📁 Folder Structure
ai-self-healing-cloud/
│
├── app/              # Flask application
├── terraform/        # AWS infrastructure provisioning
├── k8s/              # Kubernetes manifests
├── ai-engine/        # Failure detection logic
└── README.md
________________________________________
🛡 Security
•	IAM-based EKS authentication
•	Role-based access control
•	Secure ECR authentication
•	Encrypted Terraform state
________________________________________
💰 Cost Optimization
•	Free-tier optimized configuration
•	Resource limits defined
•	Controlled scaling boundaries
________________________________________
🧠 Key DevOps Concepts Demonstrated
•	Infrastructure as Code
•	Kubernetes Self-Healing
•	Horizontal Auto-Scaling
•	Observability & Monitoring
•	Failure Automation
•	Cloud-Native Deployment
•	IAM & RBAC Security
________________________________________
 📌 Professional Impact Summary
- Designed and provisioned AWS EKS infrastructure using Terraform (IaC)
- Implemented Kubernetes self-healing mechanisms and automated pod recovery
- Configured Horizontal Pod Autoscaler with CPU-based scaling thresholds
- Integrated Prometheus and Grafana for real-time monitoring and observability
- Developed a Python-based AI failure detection engine for automated deployment restart
- Optimized infrastructure for cost-efficiency under AWS Free Tier constraints________________________________________

