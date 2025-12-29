# 🛡️ Challenge 4: System Hardening (AppArmor)

## 🚩 The Problem
Even as a non-root user, a compromised process could still write files to the disk (e.g., downloading malware to `/tmp` or modifying configuration files).
* **Risk:** Persistence and payload execution.

## 🧠 Architecture Canvas
```mermaid
stateDiagram-v2
    [*] --> NginxProcess
    NginxProcess --> WriteAttempt: "touch /tmp/malware.sh"
    
    state Kernel {
        WriteAttempt --> CheckProfile
        CheckProfile --> AppArmor: Is Profile Loaded?
    }

    state AppArmor {
        k8s_deny_write --> DenyAction: Match "deny /** w"
    }

    DenyAction --> [*]: 🛑 Permission Denied (Error 13)
```

## 🛠️ The Fix

I leveraged AppArmor (Application Armor) to enforce Kernel-level mandatory access control (MAC).
1. Profile Creation: Loaded a custom profile k8s-deny-write into the Ubuntu Kernel nodes.

```plaintext
#include <tunables/global>

# Define the profile name
profile k8s-deny-write flags=(attach_disconnected) {
  #include <abstractions/base>

  # Allow reading all files
  file,

  # DENY writing to any file
  deny /** w,
}
```

2. Enforcement: Annotated the Frontend deployment to enforce this profile on the container runtime.

```yaml
annotations:
  container.apparmor.security.beta.kubernetes.io/nginx: localhost/k8s-deny-write
```

## ✅ Corresponding Output (Verification)

Command: `kubectl exec deploy/bank-frontend -- touch /usr/share/nginx/html/hacked.html`

 ```plaintext
 touch: cannot touch '/usr/share/nginx/html/hacked.html': Permission denied
 ```

 


