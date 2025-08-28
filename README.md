# Internal Service

A simple internal web service showing environment variable deployed with Helm on Kubernetes (kind), 


---

## Step-by-Step Instructions

### 1. Prerequisites

Make sure you have installed:

* Docker
* python
* kind (Kubernetes-in-Docker)
* kubectl
* Helm 


Check versions:

```bash
docker --version
kind --version
kubectl version --client
helm version
python --version
```

---

### 2. Create a kind Cluster

For a single-node cluster:

```bash
kind create cluster --name internal-service
kubectl get nodes
```

You should see 1 control-plane node.

---

### 3. Build and Load Docker Image

#### Option A: Push to Docker Hub

```bash
cd app
docker build -t <dockerhub-user>/internal-service:latest .
docker push <dockerhub-user>/internal-service:latest
```

Then Helm will pull the image from Docker Hub.

---

### 4. Deploy with Helm

The chart uses three values files:

* `values.yaml` → base defaults (image hub, tag, replicaCount, resources)
* `values-dev.yaml` → dev-specific values (name, prod=false, environment variables)
* `values-prod.yaml` → prod-specific values (name, prod=true, environment variables)

Deploy **Dev** environment:

```bash
helm install internal-dev ./charts/internal-service -f charts/internal-service/values.yaml -f charts/internal-service/values-dev.yaml
```

Deploy **Prod** environment:

```bash
helm install internal-prod ./charts/internal-service -f charts/internal-service/values.yaml -f charts/internal-service/values-prod.yaml
```

Check pods and services:

```bash
kubectl get pods
kubectl get svc
```

---

### 5. Access the Service

#### Dev

```bash
kubectl port-forward svc/internal-service-dev 8080:8080
```

Open [http://localhost:8080](http://localhost:8080) in your browser to see environment variables.

#### Prod

```bash
kubectl port-forward svc/internal-service-prod 8081:8080
```

Open [http://localhost:8081](http://localhost:8081) in your browser to see environment variables for prod.

---

### 6. Notes

* Helm merges `values.yaml` with the environment-specific file (`values-dev.yaml` or `values-prod.yaml`) when deploying.
* All environment variables, replica counts, and resource limits are configurable via the values files.


---

### 7. Cleanup (Optional)

Uninstall Helm releases:

```bash
helm uninstall internal-dev
helm uninstall internal-prod
```

Delete the kind cluster:

```bash
kind delete cluster --name internal-service
```
