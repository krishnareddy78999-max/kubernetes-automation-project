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
| python |Dashboard backend programming|
| Flask | Web-based Kubernetes monitoring dashboard|
| Kubernetes Python Client| Retrieves Kubernetes cluster information and events|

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
kubernetes-project/
│
├── ansible/
│   ├── inventory.ini
│   └── site.yml
│
├── dashboard/
│   ├── app.py
│   └── templates/
│       └── index.html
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

### Step 2: Check and Install Prerequisites Using Ansible

The Ansible playbook:
- Checks Docker installation and daemon status.
- Checks kind installation and installs it if missing.
- Checks kubectl installation and installs it if missing.
- Checks whether the Kubernetes cluster already exists.
- Creates the cluster if it does not exist.

### Step 3: Build the Custom Docker Image

The Dockerfile uses the Nginx base image and copies the custom webpage into the Nginx web directory.

```bash
docker build -t mca-nginx-app:v1 .
```

### Step 4: Load the Image into Kubernetes Nodes

The custom image is loaded into all three kind nodes so Kubernetes can run the application without pulling it from an external registry.

### Step 5: Deploy the Application

The `deployment.yaml` file defines a Kubernetes Deployment with five replicas.

The `service.yaml` file exposes the application using a NodePort Service.

### Step 6: Verify the Deployment

Ansible automatically:
1. Waits for the deployment rollout.
2. Verifies that all five replicas are ready.
3. Displays Pod placement across worker nodes.
4. Checks that all three Kubernetes nodes are Ready.
5. Checks the application HTTP response.
6. Verifies the custom webpage content.

## 7. Prerequisites


The following tools are required on the Ubuntu host:

- Docker
- Ansible
- Internet connection (required when downloading missing tools)

### Automated Prerequisite Handling

The Ansible playbook checks the required tools before starting the deployment.

- **Docker:** Checks whether Docker is installed and its daemon is running. Docker must be installed manually.
- **kind:** Automatically downloads and installs kind if it is missing.
- **kubectl:** Automatically downloads and installs kubectl if it is missing.

The playbook uses Ansible to automate the remaining cluster creation, image building, deployment and verification operations.

**Note:** Docker installation is kept manual to preserve the existing Docker storage configuration.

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

DashBoard Verification
# Start the monitoring dashboard
source dashboard-env/bin/activate
python -m dashboard.app
open
http://127.0.0.1:5000
Test the event API:
curl http://127.0.0.1:5000/api/events
Note: The Flask dashboard's application health check also requires the Nginx port-forward on port 18080 to be running.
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
