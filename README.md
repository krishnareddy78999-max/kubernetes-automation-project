# Automated Multi-Node Kubernetes Cluster Using Ansible

## Project Overview

This project demonstrates the automation of a multi-node Kubernetes cluster using Ansible, Docker, and Kubernetes.

Ansible automates the deployment and verification process, while kind (Kubernetes IN Docker) creates a local Kubernetes cluster with one control-plane node and two worker nodes.

An Nginx application is deployed with five replicas to demonstrate container orchestration, scalability, and service exposure.

## Objectives

- Create a multi-node Kubernetes cluster.
- Automate cluster and application deployment using Ansible.
- Deploy and manage containerized applications.
- Scale application replicas.
- Verify node and application health automatically.

## Technologies Used

- Ubuntu Linux
- Ansible
- Docker
- Kubernetes
- kind
- kubectl
- Nginx
- Git and GitHub

## Project Architecture

The cluster consists of:

- 1 Control Plane Node
- 2 Worker Nodes
- 5 Nginx Application Replicas

The Kubernetes nodes are running as Docker containers through kind.

## Project Structure

```text
kubernetes-automation-project/
├── ansible/
│   ├── inventory.ini
│   └── site.yml
├── deployment.yaml
├── kind-config.yaml
├── service.yaml
└── README.md
```

## Deployment

### 1. Check installed tools

```bash
docker --version
ansible --version
kind version
kubectl version --client
```

### 2. Create the Kubernetes cluster

```bash
kind create cluster --name mca-project --config kind-config.yaml
```

### 3. Deploy the application

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
```

### 4. Verify the cluster

```bash
kubectl get nodes
kubectl get pods -o wide
kubectl get services
```

### 5. Run Ansible automation

```bash
ansible-playbook -i ansible/inventory.ini ansible/site.yml
```

The Ansible playbook checks the required tools, detects or creates the cluster, deploys the Nginx application, and verifies the cluster nodes and application replicas.

## Application Scaling

The Nginx application is configured with five replicas.

To change the replica count:

```bash
kubectl scale deployment nginx-app --replicas=5
```

## Access the Application

Run:

```bash
kubectl port-forward service/nginx-app 8080:80
```

Open the following URL in your browser:

http://localhost:8080

## Verification Results

- Three Kubernetes nodes successfully reached the Ready state.
- Five Nginx Pods successfully reached the Running state.
- Application deployment and service were verified.
- Ansible successfully automated deployment and verification.

## Author

MCA Student Project

## License

This project is developed for academic purposes.
