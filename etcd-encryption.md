# 🔐 Challenge 2: Cluster Hardening (Secrets Encryption)

## 🚩 The Problem
By default, Kubernetes stores Secrets (passwords, API keys) as base64-encoded plain text in the Etcd database.
* **Risk:** Anyone with physical access to the control plane disk, or an attacker who gains access to the Etcd API, can read all cluster secrets instantly.

## 🧠 Architecture Canvas
```mermaid
sequenceDiagram
    participant Admin
    participant API as K8s API Server
    participant AES as Encryption Provider
    participant Etcd as Etcd Database

    Note over API, Etcd: ❌ INSECURE FLOW
    Admin->>API: kubectl create secret generic pass --from-literal=my-pass
    API->>Etcd: Write "my-pass" (Plain Text)

    Note over API, Etcd: ✅ SECURE FLOW
    Admin->>API: kubectl create secret generic pass --from-literal=my-pass
    API->>AES: Encrypt Data (AES-CBC)
    AES-->>API: Returns "k8s:enc:aescbc:v1:..."
    API->>Etcd: Write Encrypted Ciphertext
```

## 🛠️ The Fix

I implemented Encryption at Rest for the API Server.
1. Encryption Configuration: Created an encryption-config.yaml using the AES-CBC provider with a 32-byte high-entropy key.

```yaml
apiVersion: apiserver.config.k8s.io/v1
kind: EncryptionConfiguration
resources:
  - resources:
      - secrets
    providers:
      - aescbc:
          keys:
            - name: key1
              secret: <BASE64_ENCODED_SECRET>
      - identity: {}
```

2. API Server Reconfiguration: Modified the kube-apiserver manifest to mount this configuration and enable the --encryption-provider-config flag.

## ✅ Corresponding Output (Verification)

Command: etcdctl get /registry/secrets/default/fortress-secret

```plaintext
k8s:enc:aescbc:v1:key1:V^... (encrypted data) ...
```