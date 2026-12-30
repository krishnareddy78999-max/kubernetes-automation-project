# Automated Multi-Node Kubernetes Cluster Using Ansible

## 1. Project Overview

This project demonstrates the automation of a multi-node Kubernetes cluster using **Ansible, Docker, Kubernetes and kind**.

The project creates a local Kubernetes cluster consisting of:

- One Control Plane node
- Two Worker nodes

Ansible automates cluster creation, Docker image building, image distribution, Kubernetes deployment and application verification.

A custom Nginx web application is deployed with five replicas to demonstrate container orchestration, scalability and service exposure.

The project also includes a **Flask-based Kubernetes Monitoring Dashboard** that provides live cluster information, application health monitoring and Kubernetes event monitoring.

## 2. Project Objectives

- Create a multi-node Kubernetes cluster using kind.
- Use Docker to build a custom application image.
- Automate cluster creation and application deployment using Ansible.
- Distribute the custom Docker image across Kubernetes nodes.
- Deploy an application with multiple replicas.
- Verify node readiness, image availability and application health.
- Develop a web-based dashboard to monitor Kubernetes resources.
- Monitor Kubernetes events, including Normal and Warning events.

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
| Python | Dashboard backend programming |
| Flask | Web-based Kubernetes monitoring dashboard |
| Kubernetes Python Client | Retrieves Kubernetes cluster information and events |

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
        Control Plane          Worker Nodes
                               /         \
                          Worker 1     Worker 2
                              |           |
                              +-----+-----+
                                    |
                           Nginx Deployment
                              5 Replicas
                                    |
                         Kubernetes Service
                                    |
                             Custom Webpage

                 Flask Monitoring Dashboard
                                    |
                         Kubernetes Python Client
                                    |
                     Cluster and Event Monitoring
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

The custom image is loaded into the kind cluster nodes so Kubernetes can run the application without pulling it from an external registry.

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

### Step 7: Develop the Kubernetes Monitoring Dashboard

A web-based monitoring dashboard is developed using Python, Flask and the Kubernetes Python Client.

The dashboard provides the following features:

- **Cluster Monitoring:** Displays total and ready nodes, total and running Pods, and deployment information.
- **Pod Health Monitoring:** Displays running, pending, failed and unassigned Pods.
- **Node-wise Pod Distribution:** Shows the number of Pods running on each Kubernetes node.
- **Deployment Monitoring:** Displays desired, ready and available replicas with deployment health information.
- **Application Health Monitoring:** Checks the Nginx application HTTP response, status and response time.
- **Kubernetes Event Monitoring:** Displays Normal and Warning events with their reasons, resource details, namespace, messages and timestamps.
- **Automatic Refresh:** Refreshes dashboard information every 10 seconds.

The dashboard provides the following API endpoints:

| API Endpoint | Purpose |
|---|---|
| `/api/health` | Checks Kubernetes connectivity |
| `/api/cluster` | Retrieves cluster, node, Pod and deployment information |
| `/api/application-health` | Checks application availability |
| `/api/events` | Retrieves Kubernetes events |

The dashboard is accessible locally at:

```text
http://127.0.0.1:5000
```

**Note:** Kubernetes events are temporary records maintained by the cluster and are not permanent historical logs.

## 7. Prerequisites

The following tools are required on the Ubuntu host:

- Docker
- Ansible
- Python 3
- Internet connection (required when downloading missing tools or Python packages)

### Automated Prerequisite Handling

The Ansible playbook checks the required tools before starting deployment.

- **Docker:** Checks whether Docker is installed and its daemon is running. Docker must be installed manually.
- **kind:** Automatically downloads and installs kind if it is missing.
- **kubectl:** Automatically downloads and installs kubectl if it is missing.

The playbook uses Ansible to automate the remaining cluster creation, image building, deployment and verification operations.

**Note:** Docker installation is kept manual to preserve the existing Docker storage configuration.

## 8. How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/krishnareddy78999-max/kubernetes-automation-project.git
```

### Step 2: Move into the Project Directory

```bash
cd kubernetes-automation-project
```

### Step 3: Check the Ansible Playbook Syntax

```bash
ansible-playbook -i ansible/inventory.ini ansible/site.yml --syntax-check
```

### Step 4: Execute the Automation

```bash
ansible-playbook -i ansible/inventory.ini ansible/site.yml
```

## 9. Verification Commands

### Check Kubernetes Nodes

```bash
kubectl get nodes
```

### Check Application Pods

```bash
kubectl get pods -o wide
```

### Check Deployment

```bash
kubectl get deployment nginx-app
```

### Check Service

```bash
kubectl get service nginx-app
```

### Check Docker Image on a kind Node

```bash
docker exec mca-project-worker crictl images
```

To check the image on all three nodes:

```bash
for node in mca-project-control-plane mca-project-worker mca-project-worker2; do
    echo "Checking $node"
    docker exec "$node" crictl images | grep mca-nginx-app
done
```

### Access the Application Locally

```bash
kubectl --context kind-mca-project port-forward service/nginx-app 8080:80
```

Open the following address in a browser:

```text
http://localhost:8080
```

### Dashboard Verification

Create and activate a Python virtual environment if one does not already exist:

```bash
python3 -m venv dashboard-env
source dashboard-env/bin/activate
```

Install the dashboard dependencies:

```bash
pip install Flask kubernetes
```

Start the dashboard:

```bash
python -m dashboard.app
```

Open the dashboard:

```text
http://127.0.0.1:5000
```

**Important:** The dashboard's application health check uses port `18080`. Open another terminal and run the following command while the dashboard is running:

```bash
kubectl --context kind-mca-project port-forward service/nginx-app 18080:80
```

Test the Kubernetes event API:

```bash
curl http://127.0.0.1:5000/api/events
```

## 10. Expected Results

The completed project demonstrates:

- Three Kubernetes nodes in Ready state.
- Five Nginx application replicas in Running state.
- Application Pods scheduled across the available worker nodes.
- Custom Docker image available on all three Kubernetes nodes.
- Kubernetes Service successfully exposing the application.
- Ansible automation completing without task failures.
- Successful HTTP health check of the custom webpage.
- Live Kubernetes cluster information displayed on the monitoring dashboard.
- Pod health, node-wise Pod distribution and deployment information.
- Kubernetes Normal and Warning events displayed on the dashboard.
- Automatic dashboard data refresh every 10 seconds.

## 11. Conclusion

This project demonstrates how Ansible can automate a local multi-node Kubernetes deployment using Docker and kind.

It combines infrastructure automation, container image creation, Kubernetes orchestration and application health verification in a reusable playbook.

The Flask-based monitoring dashboard further enhances the project by providing live cluster monitoring, application health checks and Kubernetes event monitoring.

The project provides practical experience with DevOps tools, container orchestration, infrastructure automation and web-based monitoring.

## 12. Repository

**GitHub Repository:**

https://github.com/krishnareddy78999-max/kubernetes-automation-project
