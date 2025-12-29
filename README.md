# 🏰 The Fortress: Kubernetes Security Hardening Lab

## 📖 Overview
"The Fortress" is a comprehensive security engineering project designed to transform a vulnerable, insecure Kubernetes cluster into a hardened, zero-trust environment. This project demonstrates advanced proficiency in the **Certified Kubernetes Security Specialist (CKS)** domains.

The objective was to take a standard 3-tier application (Frontend, API, Database) and apply defense-in-depth strategies across the Supply Chain, Network, System, and Runtime layers.

## 🏗️ Architecture
* **Cluster:** Kind (Kubernetes in Docker)
* **OS:** Ubuntu 24.04 (Kernel Level Enforcement)
* **Tools:** AppArmor, Falco, Trivy, Network Policies, Etcd Encryption.

## 🛠️ Installation & Setup

### 1. Prerequisites
Ensure you have the following tools installed on your host machine (Linux/Ubuntu recommended for AppArmor support):
* [Docker](https://docs.docker.com/get-docker/)
* [Kind](https://kind.sigs.k8s.io/) (v0.20.0+)
* [Kubectl](https://kubernetes.io/docs/tasks/tools/)
* [Helm](https://helm.sh/)
* [Trivy](https://aquasecurity.github.io/trivy/)

### 2. Initialize the Cluster
Create a local Kubernetes cluster using Kind.
```bash
kind create cluster --name fortress --image kindest/node:v1.30.0
```

### 3. Load AppArmor Profiles (Host Level)

Since Kind shares the host kernel, the AppArmor profile must be loaded on the host (your laptop) first.

```bash
# 1. Create the profile
sudo sh -c 'echo "profile k8s-deny-write flags=(attach_disconnected) { file, deny /** w, }" > /etc/apparmor.d/k8s-deny-write'

# 2. Load it into the Kernel
sudo apparmor_parser -r /etc/apparmor.d/k8s-deny-write
```
### 4. Install Runtime Security (Falco)

Deploy Falco using Helm to monitor for runtime threats.

```bash
helm repo add falcosecurity [https://falcosecurity.github.io/charts](https://falcosecurity.github.io/charts)
helm install falco falcosecurity/falco \
  --namespace falco --create-namespace \
  --set driver.kind=modern_ebpf \
  --set tty=true
```

### 5. Start Pods and Services

Deploy the secured application stack (Database, API, and Frontend) along with their services and network policies.

```bash
# Apply all manifests from the insecure/ folder
kubectl apply -f insecure/
```

### 6. Verify Application Status

Ensure all pods are running and healthy before testing security controls.

```bash
kubectl get pods -w
# Wait until all pods show STATUS: Running
```

## 🛡️ Security Layers Implemented
| Layer | Vulnerability | Remediation | Status |
| :--- | :--- | :--- | :--- |
| **Supply Chain** | Container running as Root (UID 0) | Refactored Dockerfile to use Non-Root User (10001) | ✅ Secured |
| **Data (Etcd)** | Secrets stored in plain text | Enabled Encryption at Rest (AES-CBC) | ✅ Secured |
| **Network** | Flat network (All-to-All traffic) | Implemented Default Deny + Allow-Listed Ingress/Egress | ✅ Secured |
| **System** | Unrestricted file writes | Enforced AppArmor Profile (`k8s-deny-write`) | ✅ Secured |
| **Runtime** | Invisible intrusions | Deployed Falco for behavioral detection & alerting | ✅ Secured |
| **Vulnerability**| High CVE counts in base images | Implemented Trivy scanning pipeline | ✅ Secured |

## 🧪 Verification

To verify the security controls are active, run the following proofs:

### 1. Verify AppArmor Block:

```bash
kubectl exec deploy/bank-frontend -- touch /tmp/malware
# Expected: Permission denied
```

### 2. Verify Network Isolation:

```bash
kubectl exec deploy/bank-frontend -- wget -qO- http://bank-db:5432
# Expected: Connection refused (or timeout)
```

### 3. Verify Runtime Detection:
```bash
kubectl logs -l app.kubernetes.io/name=falco -n falco -f
# Open a shell in another terminal: kubectl exec -it deploy/bank-frontend -- sh
# Expected: "Notice A shell was spawned..."
```
---
*Project maintained by Likhith*