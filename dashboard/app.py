from flask import Flask, jsonify, render_template
from kubernetes import client, config
from kubernetes.config.config_exception import ConfigException
from datetime import datetime, timezone
import requests
import time

app = Flask(__name__)


def get_kubernetes_clients():
    try:
        config.load_kube_config()
    except ConfigException:
        config.load_incluster_config()

    return client.CoreV1Api(), client.AppsV1Api()


def get_node_role(node):
    labels = node.metadata.labels or {}

    if "node-role.kubernetes.io/control-plane" in labels:
        return "control-plane"

    if "node-role.kubernetes.io/master" in labels:
        return "control-plane"

    return "worker"


@app.route("/")
def dashboard():
    return render_template("index.html")


@app.route("/api/health")
def health():
    try:
        core_api, _ = get_kubernetes_clients()
        core_api.list_node(limit=1)

        return jsonify({
            "status": "Connected",
            "timestamp": datetime.now(timezone.utc).isoformat()
        })

    except Exception as error:
        return jsonify({
            "status": "Disconnected",
            "error": str(error)
        }), 503


@app.route("/api/cluster")
def cluster_data():
    try:
        core_api, apps_api = get_kubernetes_clients()

        nodes = core_api.list_node().items
        pods = core_api.list_pod_for_all_namespaces().items
        deployments = apps_api.list_deployment_for_all_namespaces().items

        # Node information
        node_data = []

        for node in nodes:
            conditions = node.status.conditions or []

            ready = any(
                condition.type == "Ready"
                and condition.status == "True"
                for condition in conditions
            )

            node_data.append({
                "name": node.metadata.name,
                "status": "Ready" if ready else "NotReady",
                "role": get_node_role(node)
            })

        # Pod information and distribution
        pod_data = []
        distribution = {}

        for node in node_data:
            distribution[node["name"]] = {
                "node": node["name"],
                "role": node["role"],
                "total": 0,
                "running": 0,
                "pending": 0,
                "failed": 0,
                "other": 0
            }

        unassigned_pods = 0

        for pod in pods:
            status = pod.status.phase or "Unknown"
            node_name = pod.spec.node_name or "Unassigned"

            pod_data.append({
                "name": pod.metadata.name,
                "namespace": pod.metadata.namespace,
                "status": status,
                "node": node_name,
                "containers": [
                    container.image
                    for container in (pod.spec.containers or [])
                ]
            })

            if node_name in distribution:
                distribution[node_name]["total"] += 1

                if status == "Running":
                    distribution[node_name]["running"] += 1
                elif status == "Pending":
                    distribution[node_name]["pending"] += 1
                elif status == "Failed":
                    distribution[node_name]["failed"] += 1
                else:
                    distribution[node_name]["other"] += 1
            else:
                unassigned_pods += 1

        # Deployment health
        deployment_data = []

        for deployment in deployments:
            desired = deployment.spec.replicas or 0
            ready = deployment.status.ready_replicas or 0
            available = deployment.status.available_replicas or 0

            health_percentage = (
                round((ready / desired) * 100, 1)
                if desired > 0 else 100
            )

            deployment_data.append({
                "name": deployment.metadata.name,
                "namespace": deployment.metadata.namespace,
                "desired": desired,
                "ready": ready,
                "available": available,
                "health_percentage": health_percentage,
                "healthy": ready >= desired and available >= desired
            })

        running_pods = sum(
            1 for pod in pod_data if pod["status"] == "Running"
        )

        pending_pods = sum(
            1 for pod in pod_data if pod["status"] == "Pending"
        )

        failed_pods = sum(
            1 for pod in pod_data if pod["status"] == "Failed"
        )

        return jsonify({
            "cluster": {
                "total_nodes": len(nodes),
                "ready_nodes": sum(
                    1 for node in node_data
                    if node["status"] == "Ready"
                ),
                "total_pods": len(pods),
                "running_pods": running_pods,
                "pending_pods": pending_pods,
                "failed_pods": failed_pods,
                "unassigned_pods": unassigned_pods,
                "total_deployments": len(deployments)
            },
            "nodes": node_data,
            "pods": pod_data,
            "pod_distribution": list(distribution.values()),
            "deployments": deployment_data,
            "timestamp": datetime.now(timezone.utc).isoformat()
        })

    except Exception as error:
        return jsonify({
            "error": str(error)
        }), 500



@app.route("/api/events")
def events_data():
    try:
        core_api, _ = get_kubernetes_clients()
        events = core_api.list_event_for_all_namespaces().items

        event_data = []

        for event in events:
            timestamp = (
                event.last_timestamp
                or event.event_time
                or event.first_timestamp
                or event.metadata.creation_timestamp
            )

            event_data.append({
                "namespace": event.metadata.namespace or "Unknown",
                "type": event.type or "Unknown",
                "reason": event.reason or "Unknown",
                "resource_kind": event.involved_object.kind or "Unknown",
                "resource_name": event.involved_object.name or "Unknown",
                "message": event.message or "",
                "timestamp": timestamp.isoformat() if timestamp else None
            })

        event_data.sort(
            key=lambda item: item["timestamp"] or "",
            reverse=True
        )

        return jsonify({
            "total_events": len(event_data),
            "events": event_data[:50],
            "timestamp": datetime.now(timezone.utc).isoformat()
        })

    except Exception as error:
        return jsonify({
            "error": str(error)
        }), 500


@app.route("/api/application-health")
def application_health():
    start_time = time.perf_counter()

    try:
        response = requests.get(
            "http://127.0.0.1:18080",
            timeout=5
        )

        response_time = round(
            (time.perf_counter() - start_time) * 1000,
            2
        )

        return jsonify({
            "status": "Online" if response.ok else "Offline",
            "http_status": response.status_code,
            "response_time_ms": response_time,
            "checked_at": datetime.now(timezone.utc).isoformat()
        })

    except requests.RequestException as error:
        return jsonify({
            "status": "Offline",
            "error": str(error),
            "checked_at": datetime.now(timezone.utc).isoformat()
        }), 503


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
