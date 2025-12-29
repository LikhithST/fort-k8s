# 🚨 Challenge 5: Runtime Security & Observability

## 🚩 The Problem
Static defenses (firewalls, permissions) can be bypassed. We needed a way to detect *active* attacks happening in real-time, such as a hacker spawning a shell.

## 🧠 Architecture Canvas
```mermaid
graph TD
    Attacker[🏴‍☠️ Attacker] -->|1. Spawns Shell| Pod(Frontend Pod)
    
    subgraph "Kernel Space (eBPF)"
      Pod -->|"2. Syscall: execve()"| Driver[Falco Driver]
    end
    
    subgraph "User Space"
      Driver -->|3. Send Event| Engine[Falco Engine]
      Engine -->|4. Compare Rules| Rules{Rule: Shell in Container}
      Rules -->|Match!| Alert[🚨 ALERT: Notice Shell Spawned]
    end
    
    style Attacker fill:#fab1a0
    style Alert fill:#ff7675,stroke-width:4px
```

## 🛠️ The Fix

I deployed Falco (Runtime Detection) and Trivy (Vulnerability Scanning).
1. Falco (The Security Camera): Installed Falco using Helm with eBPF drivers to monitor Linux syscalls.

        Detection Rule: "Terminal shell in container"

2. Trivy (The Supply Chain Scanner): Integrated Trivy to scan images before deployment to identify critical CVEs.

## ✅ Corresponding Output (Verification)
1. Trivy Scan: `Command: trivy image nginx:1.14`

```plaintext
Total: 341 (UNKNOWN: 6, LOW: 198, MEDIUM: 89, HIGH: 34, CRITICAL: 14)
```

2. Falco Alert: Action: `kubectl exec -it deploy/bank-frontend -- bash` Log Output:

```plaintext
Notice A shell was spawned in a container with an attached terminal (user=root k8s.pod=bank-frontend-...)
```