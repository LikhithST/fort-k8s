# 🕸️ Challenge 3: Network Security (Zero Trust)

## 🚩 The Problem
The cluster had a "Flat Network." Every pod could talk to every other pod.
* **Risk:** If the Frontend was compromised, the attacker had direct network access to the Database and the API, allowing for lateral movement.

## 🧠 Architecture Canvas
```mermaid
graph LR
    User((User))
    Hacker((Hacker))
    
    subgraph K8s Cluster
      FE[Frontend]
      API[Backend API]
      DB[(Database)]
    end

    %% Traffic Flows
    User -->|Allowed:80| FE
    FE -->|Allowed:5000| API
    API -->|Allowed:5432| DB

    %% Blocked Flows
    Hacker -.->|❌ BLOCKED| API
    Hacker -.->|❌ BLOCKED| DB
    FE -.->|❌ BLOCKED| DB
    
    style FE fill:#74b9ff,stroke:#0984e3
    style API fill:#a29bfe,stroke:#6c5ce7
    style DB fill:#dfe6e9,stroke:#636e72
    style Hacker fill:#ff7675,stroke:#d63031
```
## 🛠️ The Fix
I implemented a Zero Trust network model using Kubernetes NetworkPolicies.

1. The "Kill Switch" (Default Deny): Applied a blanket policy to block ALL traffic by default.

```yaml
kind: NetworkPolicy
spec:
  podSelector: {}
  policyTypes:
  - Ingress
  - Egress
```

2. Allow-Listing (Strict Segmentation): Opened only the specific paths required for the application to function.

```yaml
# Example: Allow Frontend -> API Only
kind: NetworkPolicy
spec:
  podSelector:
    matchLabels:
      app: bank-api
  ingress:
  - from:
    - podSelector:
        matchLabels:
          app: bank-frontend
```

## ✅ Corresponding Output (Verification)

Test 1: Unauthorized Access Command: kubectl exec deploy/bank-frontend -- wget -qO- http://bank-db:5432

```plaintext
wget: can't connect to remote host (10.244.0.5): Connection refused
```

Test 2: Authorized Access Command: kubectl exec deploy/bank-frontend -- wget -qO- http://bank-api:5000

```plaintext
HTTP/1.1 200 OK
```

