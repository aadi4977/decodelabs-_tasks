# Project 2: The Server Commander ☁️
**DecodeLabs Cloud Computing Internship (AWS/Azure) — Batch 2026**
**By Aadi Gupta**

🔗 **Live Demo:** http://65.2.130.102 *(link is only active while the EC2 instance is running)*

## 📌 Scenario
A startup needs a dedicated server with full OS-level control to install
custom software and security patches. This project provisions a virtual
machine from scratch, secures it, and deploys a live web server on it.

## 🎯 Objective
Act as a SysAdmin: launch a Linux VM, connect via SSH, install a web
server, and host a custom "Welcome to DecodeLabs" webpage — all through
the command line.

## 🛠️ Tools Used
- AWS EC2 (Amazon Linux 2023, t2.micro — Free Tier)
- SSH (OpenSSH / PuTTY)
- Nginx
- Linux command line (dnf, systemctl, nano)

## 🚀 Steps Performed

### Phase 1 — Provisioning
Launched an EC2 instance via the AWS Management Console:
- AMI: Amazon Linux 2023
- Instance type: t2.micro (Free Tier)
- Created a new key pair and downloaded the `.pem` file

### Phase 2 — Securing the Perimeter (Security Group)
Configured inbound rules (firewall is deny-all by default):
| Type  | Port | Source          |
|-------|------|-----------------|
| SSH   | 22   | My IP only      |
| HTTP  | 80   | Anywhere (0.0.0.0/0) |
| HTTPS | 443  | Anywhere (0.0.0.0/0) |

### Phase 3 — The Handshake (SSH Connection)
```bash
chmod 400 keyname.pem
ssh -i keyname.pem ec2-user@<Public-IP>
```

### Phase 4 — Deploying the Payload (Web Server)
```bash
sudo dnf update -y
sudo dnf install nginx -y
sudo systemctl start nginx
sudo systemctl enable nginx
```

### Phase 5 — Customizing the Asset
Edited `/usr/share/nginx/html/index.html` (see `index.html` in this repo)
with a custom "Welcome to DecodeLabs" page.

### Phase 6 — Verification
Visited `http://<Public-IP>` in a browser and confirmed the page loaded.

## ✅ Outcome
- Virtual machine provisioned and running
- Firewall/security group locked down correctly
- Key-based SSH authentication working
- Nginx installed and serving a custom webpage live on the internet

## 📸 Screenshots
See the `screenshots/` folder for:
- EC2 instance dashboard
- Security group configuration
- SSH terminal session with nginx installation
- Final live webpage in browser

---
**DecodeLabs** | Cloud Computing Internship, Project 2
