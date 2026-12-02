# Automated Multi-Node Kubernetes Cluster Using Ansible

## 1. Project Overview

This project demonstrates the automation of a multi-node Kubernetes cluster using **Ansible, Docker, Kubernetes and kind**.

The project creates a local Kubernetes cluster consisting of:
- One Control Plane node
- Two Worker nodes

Ansible automates the cluster creation, Docker image building, image distribution, Kubernetes deployment and application verification.

A custom Nginx web application is deployed with five replicas to demonstrate container orchestration, scalability and service exposure.

## 2. Project Objectives

- Create a multi-node Kubernetes cluster using kind.
- Use Docker to build a custom application image.
- Automate cluster creation and application deployment using Ansible.
- Distribute the custom Docker image across all Kubernetes nodes.
- Deploy an application with multiple replicas.
- Verify node readiness, image availability and application health.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Ansible | Automation and orchestration |
| Docker | Container image building and node containers |
| Kubernetes | Container orchestration |
| kind | Local multi-node Kubernetes cluster |
| kubectl | Kubernetes cluster management |
| Nginx | Web application server |
| Ubuntu | Host operating system |

## 4. Project Architecture

The project uses kind to create three Kubernetes nodes as Docker containers.

```text
              Ubuntu Host
                  |
                Ansible
                  |
             Docker Engine
                  |
          kind Kubernetes Cluster
                  |
       +----------+----------+
       |                     |
 Control Plane           Worker Nodes
                         /           \
                  Worker 1         Worker 2
                      |                |
                      +----------------+
                              |
                     Nginx Deployment
                         5 Replicas
                              |
                      Kubernetes Service
                              |
                       Custom Webpage
```

**Note:** The three Kubernetes nodes are Docker containers managed by kind. They are not separate physical machines.

## 5. Project Structure

```text
kubernetes-project/
│
├── ansible/
│   ├── inventory.ini
│   └── site.yml
│
├── Dockerfile
├── index.html
├── kind-config.yaml
├── deployment.yaml
├── service.yaml
└── README.md
```

## 6. Implementation

### Step 1: Configure the Kubernetes Cluster

The `kind-config.yaml` file defines:
- One control-plane node
- Two worker nodes

kind creates the cluster using Docker containers.

### Step 2: Build the Custom Docker Image

The Dockerfile uses the Nginx base image and copies the custom webpage into the Nginx web directory.

```bash
docker build -t mca-nginx-app:v1 .
```

### Step 3: Load the Image into Kubernetes Nodes

The custom image is loaded into all three kind nodes.

```bash
kind load docker-image mca-nginx-app:v1 --name mca-project
```

This allows Kubernetes to run the application without pulling the image from an external registry.

### Step 4: Deploy the Application

The `deployment.yaml` file defines a Kubernetes Deployment with five replicas.

The `service.yaml` file exposes the application using a NodePort service.

### Step 5: Automate Using Ansible

The Ansible playbook (`ansible/site.yml`) automates the following operations:

1. Check Docker installation.
2. Check kind installation.
3. Check kubectl installation.
4. Check existing kind clusters.
5. Create the cluster if it does not exist.
6. Wait for Kubernetes nodes to become Ready.
7. Build the custom Docker image.
8. Load the image into all three Kubernetes nodes.
9. Verify image availability on every node.
10. Deploy the Nginx application.
11. Apply the Kubernetes Service.
12. Wait for deployment rollout.
13. Verify five ready replicas.
14. Display Pod placement across worker nodes.
15. Verify all three Kubernetes nodes.
16. Check the application HTTP response and custom webpage content.

## 7. Prerequisites

The following tools must be installed on the Ubuntu host before executing the playbook:

- Docker
- kind
- kubectl
- Ansible

The current playbook checks these prerequisites; it does not install them automatically.

## 8. How to Run the Project

Clone the repository:

```bash
git clone https://github.com/krishnareddy78999-max/kubernetes-automation-project.git
```

Move into the project directory:

```bash
cd kubernetes-automation-project
```

Check the Ansible playbook syntax:

```bash
ansible-playbook -i ansible/inventory.ini ansible/site.yml --syntax-check
```

Execute the automation:

```bash
ansible-playbook -i ansible/inventory.ini ansible/site.yml
```

## 9. Verification Commands

Check Kubernetes nodes:

```bash
kubectl get nodes
```

Check application Pods:

```bash
kubectl get pods -o wide
```

Check Deployment:

```bash
kubectl get deployment nginx-app
```

Check Service:

```bash
kubectl get service nginx-app
```

Check Docker image on a kind node:

```bash
docker exec mca-project-worker crictl images
```

Access the application locally:

```bash
kubectl port-forward service/nginx-app 8080:80
```

Open the following address in a browser:

```text
http://localhost:8080
```

## 10. Expected Results

The completed project demonstrates:

- Three Kubernetes nodes in Ready state.
- Five Nginx application replicas in Running state.
- Application Pods distributed across the two worker nodes.
- Custom Docker image available on all three Kubernetes nodes.
- Kubernetes Service successfully exposing the application.
- Ansible automation completing without task failures.
- Successful HTTP health check of the custom webpage.

## 11. Conclusion

This project demonstrates how Ansible can automate a local multi-node Kubernetes deployment using Docker and kind.

It combines infrastructure automation, container image creation, Kubernetes orchestration and application health verification in a reusable playbook.

The project provides practical experience with DevOps tools and containerized application deployment.

## 12. Repository

GitHub: https://github.com/krishnareddy78999-max/kubernetes-automation-project
