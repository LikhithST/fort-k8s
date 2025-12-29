# 📦 Challenge 1: Supply Chain Security

## 🚩 The Problem
The legacy application containers were configured to run as `root` (UID 0).
* **Risk:** If a hacker compromised the application (via RCE), they would inherit root privileges inside the container, making container breakout attacks significantly easier.

## 🧠 Architecture Canvas
```mermaid
graph TD
    subgraph VULNERABLE [❌ BEFORE: Root Privileges]
      A[Hacker] -->|Exploit RCE| B(Container Process)
      B -->|Inherits UID 0| C[Root Access to Node]
      style VULNERABLE fill:#ffe6e6,stroke:#ff0000
    end

    subgraph SECURED [✅ AFTER: Least Privilege]
      D[Hacker] -->|Exploit RCE| E(Container Process)
      E -->|Trapped as UID 10001| F[Access Denied]
      style SECURED fill:#e6fffa,stroke:#00b894
    end
```

## 🛠️ The Fix

I refactored the container image build process to enforce the "Principle of Least Privilege."
1. Dockerfile Hardening: Modified the Dockerfile to create a dedicated service user and switch context before execution.

```Dockerfile
# BEFORE (Vulnerable)
# (Running as default Root)
CMD ["./bank-app"]

# AFTER (Secured)
RUN addgroup -S bank && adduser -S bank -G bank
USER 10001
CMD ["./bank-app"]
```

2. Kubernetes SecurityContext: Updated Deployment manifests to strictly forbid root execution.
```yaml
securityContext:
  runAsUser: 10001
  runAsGroup: 3000
  runAsNonRoot: true
  allowPrivilegeEscalation: false
```

## ✅ Corresponding Output (Verification)

Command: kubectl exec deploy/bank-frontend -- whoami

```plaintext
bank # no longer root
```