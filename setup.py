#!/usr/bin/env python3
"""
Setup script for Ansible samples repository
Creates the complete directory structure and all files
"""

import os
import sys
from pathlib import Path

# Define the base directory
BASE_DIR = Path.home() / "work" / "ansiblesamples"

# Color codes for output
GREEN = '\033[0;32m'
BLUE = '\033[0;34m'
YELLOW = '\033[0;33m'
NC = '\033[0m'  # No Color

def create_directory_structure():
    """Create the directory structure"""
    print(f"{GREEN}Creating directory structure at: {BASE_DIR}{NC}")
    
    # Create directories
    (BASE_DIR / "playbooks").mkdir(parents=True, exist_ok=True)
    (BASE_DIR / "group_vars").mkdir(exist_ok=True)
    (BASE_DIR / "templates").mkdir(exist_ok=True)
    
    # Change to base directory
    os.chdir(BASE_DIR)

def create_gitignore():
    """Create .gitignore file"""
    content = """# Ansible
*.retry
ansible.log
/retry/

# User inventory and configuration files
inventory/
inventory/*
!inventory.example
group_vars/*
!group_vars/all.yml.example
host_vars/
*.inventory
my-*

# Vault password files
.vault_pass
vault_password_file
*.vault

# SSH keys
*.pem
*.key
id_rsa*
id_dsa*
id_ecdsa*
id_ed25519*

# Sensitive configuration files
**/secrets.yml
**/credentials.yml
**/passwords.yml
**/private.yml
**/production.yml

# Backup files
*.bak
*.backup
*~
*.swp
*.swo

# OS files
.DS_Store
Thumbs.db
.idea/
.vscode/
*.sublime-*

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.env

# Logs
logs/
*.log

# Temporary files
tmp/
temp/
.tmp/

# Terraform files (if using Terraform for infrastructure)
*.tfstate
*.tfstate.*
.terraform/

# Documentation builds
docs/_build/
site/

# Test files
.coverage
.pytest_cache/
htmlcov/

# Custom SSL certificates
*.crt
*.csr
*.key
*.pem

# Fact cache
/tmp/ansible_facts_cache/
"""
    with open(".gitignore", "w") as f:
        f.write(content)
    print(f"{GREEN}Created .gitignore{NC}")

def create_ansible_cfg():
    """Create ansible.cfg file"""
    content = """[defaults]
# Inventory file location - specify with -i flag or ANSIBLE_INVENTORY environment variable
# inventory = /path/to/your/inventory

# Disable host key checking for development
host_key_checking = False

# Default user
remote_user = ubuntu

# Roles path
roles_path = ./roles

# Fact caching
gathering = smart
fact_caching = jsonfile
fact_caching_connection = /tmp/ansible_facts_cache
fact_caching_timeout = 86400

# Retry files
retry_files_enabled = True
retry_files_save_path = ./retry

# Display
stdout_callback = yaml
display_skipped_hosts = False
display_args_to_stdout = False

# Performance
forks = 10
pipelining = True

# Logs
log_path = ./ansible.log

[inventory]
enable_plugins = yaml, ini, script

[privilege_escalation]
become = True
become_method = sudo
become_user = root
become_ask_pass = False

[ssh_connection]
ssh_args = -o ControlMaster=auto -o ControlPersist=30m -o ServerAliveInterval=60
control_path = /tmp/ansible-ssh-%%h-%%p-%%r
pipelining = True
"""
    with open("ansible.cfg", "w") as f:
        f.write(content)
    print(f"{GREEN}Created ansible.cfg{NC}")

def create_inventory_example():
    """Create inventory.example file"""
    content = """# Example Inventory File
# Copy this file to your own location and customize with your actual hosts
# Usage: ansible-playbook -i /path/to/your/inventory playbooks/playbook.yml

[all:vars]
# Configure these variables according to your environment
ansible_user=ubuntu
ansible_ssh_private_key_file=~/.ssh/id_rsa
ansible_python_interpreter=/usr/bin/python3

# Example host definitions - replace with your actual hosts
[webservers]
web1.example.com ansible_host=10.0.1.10
web2.example.com ansible_host=10.0.1.11
web3.example.com ansible_host=10.0.1.12

[database]
db1.example.com ansible_host=10.0.2.10

[cache]
redis1.example.com ansible_host=10.0.3.10

[monitoring]
monitor1.example.com ansible_host=10.0.4.10

[elasticsearch]
elastic1.example.com ansible_host=10.0.5.10

[loadbalancer]
lb1.example.com ansible_host=10.0.6.10

[kubernetes]
k8s-master.example.com ansible_host=10.0.7.10
k8s-worker1.example.com ansible_host=10.0.7.11
k8s-worker2.example.com ansible_host=10.0.7.12

[runners]
runner1.example.com ansible_host=10.0.8.10

# Group definitions
[web:children]
webservers
loadbalancer

[data:children]
database
cache
elasticsearch

# You can also use patterns:
# web[01:10].example.com
# db-[a:c].example.com

# Or specify connection variables per host:
# special.example.com ansible_host=10.0.9.10 ansible_user=admin ansible_port=2222
"""
    with open("inventory.example", "w") as f:
        f.write(content)
    print(f"{GREEN}Created inventory.example{NC}")

def create_group_vars():
    """Create group_vars/all.yml.example file"""
    content = """---
# Example Global Variables
# Copy this file to your own location and customize as needed
# Usage: ansible-playbook -i inventory playbooks/playbook.yml -e @/path/to/your/vars.yml

# Common settings
timezone: UTC
ntp_servers:
  - 0.pool.ntp.org
  - 1.pool.ntp.org

# Package management
update_cache_valid_time: 3600
package_upgrade: safe

# Security settings
ssh_port: 22
ssh_password_authentication: no
ssh_permit_root_login: no
firewall_allowed_ports:
  - 22
  - 80
  - 443

# User management - customize with your users and SSH keys
admin_users:
  - username: devops
    groups: ["sudo", "adm"]
    shell: /bin/bash
    # ssh_key: "ssh-rsa AAAAB3... your-key-here"
  - username: ansible
    groups: ["sudo"]
    shell: /bin/bash
    # ssh_key: "ssh-rsa AAAAB3... your-key-here"

# Monitoring - update with your monitoring server
monitoring_server: monitor.example.com
monitoring_port: 9090

# Logging - update with your log server
log_server: logs.example.com
log_port: 514
log_retention_days: 30

# Backup settings
backup_retention_days: 7
backup_directory: /var/backups
backup_schedule:
  hour: 2
  minute: 0

# DNS servers
dns_servers:
  - 8.8.8.8
  - 8.8.4.4
  - 1.1.1.1

# Common packages to install
common_packages:
  - curl
  - wget
  - vim
  - htop
  - git
  - unzip
  - net-tools
  - iotop
  - sysstat

# Python packages
python_packages:
  - pip
  - setuptools
  - virtualenv

# System limits
ulimit_settings:
  - { name: 'nofile', type: 'soft', value: '65536' }
  - { name: 'nofile', type: 'hard', value: '65536' }
  - { name: 'nproc', type: 'soft', value: '65536' }
  - { name: 'nproc', type: 'hard', value: '65536' }

# Application-specific variables (override as needed)
# MySQL
mysql_root_password: "ChangeMe123!"
mysql_backup_enabled: true

# Redis
redis_password: "ChangeMe456!"
redis_maxmemory: "1gb"

# WordPress
wordpress_db_password: "ChangeMe789!"
wordpress_admin_password: "ChangeMe012!"
wordpress_admin_email: "admin@example.com"

# GitLab Runner
gitlab_runner_registration_token: "YOUR_TOKEN_HERE"
gitlab_runner_coordinator_url: "https://gitlab.example.com"

# Elasticsearch
elastic_heap_size: "2g"
elastic_cluster_name: "my-cluster"
"""
    with open("group_vars/all.yml.example", "w") as f:
        f.write(content)
    print(f"{GREEN}Created group_vars/all.yml.example{NC}")

def create_playbook_01():
    """Create playbook 01-system-update.yml"""
    content = """---
# Playbook: System Update and Upgrade
# Description: Updates package cache and upgrades all packages on Debian/Ubuntu and RHEL/CentOS systems
# Usage: ansible-playbook -i inventory 01-system-update.yml

- name: System Update and Upgrade
  hosts: all
  become: yes
  gather_facts: yes
  
  tasks:
    - name: Update apt cache (Debian/Ubuntu)
      apt:
        update_cache: yes
        cache_valid_time: 3600
      when: ansible_os_family == "Debian"
      
    - name: Upgrade all packages (Debian/Ubuntu)
      apt:
        upgrade: dist
        autoremove: yes
        autoclean: yes
      when: ansible_os_family == "Debian"
      
    - name: Update yum cache (RHEL/CentOS)
      yum:
        update_cache: yes
      when: ansible_os_family == "RedHat"
      
    - name: Upgrade all packages (RHEL/CentOS)
      yum:
        name: '*'
        state: latest
      when: ansible_os_family == "RedHat"
      
    - name: Check if reboot is required (Debian/Ubuntu)
      stat:
        path: /var/run/reboot-required
      register: reboot_required_file
      when: ansible_os_family == "Debian"
      
    - name: Notify if reboot is required
      debug:
        msg: "Reboot is required on {{ inventory_hostname }}"
      when: 
        - ansible_os_family == "Debian"
        - reboot_required_file.stat.exists
"""
    with open("playbooks/01-system-update.yml", "w") as f:
        f.write(content)
    print(f"{GREEN}Created playbooks/01-system-update.yml{NC}")

def create_readme():
    """Create README.md file"""
    with open("README.md", "w") as f:
        f.write("""# Ansible Playbook Samples

A comprehensive collection of 15 production-ready Ansible playbooks for common DevOps tasks and infrastructure automation.

## 📋 Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Repository Structure](#repository-structure)
- [Playbook Descriptions](#playbook-descriptions)
- [Getting Started](#getting-started)
- [Usage Examples](#usage-examples)
- [Best Practices](#best-practices)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This repository contains battle-tested Ansible playbooks for various infrastructure automation scenarios including:

- System administration and hardening
- Application deployment
- Container orchestration
- Database management
- Monitoring and logging
- Load balancing
- CI/CD setup

## 🔧 Prerequisites

- Ansible 2.9+ installed on your control machine
- Python 3.6+ 
- SSH access to target hosts
- Sudo privileges on target hosts

### Installation

```bash
# Ubuntu/Debian
sudo apt update
sudo apt install ansible

# RHEL/CentOS
sudo yum install epel-release
sudo yum install ansible

# macOS
brew install ansible

# Python pip
pip install ansible
```

## 📁 Repository Structure

```
ansiblesamples/
├── README.md
├── LICENSE
├── .gitignore
├── ansible.cfg
├── inventory.example
├── group_vars/
│   └── all.yml.example
├── playbooks/
│   ├── 01-system-update.yml
│   ├── 02-user-management.yml
│   ├── 03-docker-install.yml
│   ├── 04-nginx-webserver.yml
│   ├── 05-security-hardening.yml
│   ├── 06-mysql-database.yml
│   ├── 07-monitoring-stack.yml
│   ├── 08-backup-restore.yml
│   ├── 09-kubernetes-node.yml
│   ├── 10-log-management.yml
│   ├── 11-redis-cache.yml
│   ├── 12-gitlab-runner.yml
│   ├── 13-elasticsearch-setup.yml
│   ├── 14-haproxy-loadbalancer.yml
│   └── 15-wordpress-deployment.yml
└── templates/
    ├── nginx-site.conf.j2.example
    └── wp-config.php.j2.example
```

## 📚 Playbook Descriptions

### System Administration

#### 01-system-update.yml
Updates and upgrades system packages on Debian/Ubuntu and RHEL/CentOS systems. Includes reboot detection.

#### 02-user-management.yml
Creates user accounts, manages SSH keys, and configures sudo access for administrative users.

#### 05-security-hardening.yml
Implements basic security hardening including SSH configuration, firewall rules, and fail2ban setup.

### Container & Orchestration

#### 03-docker-install.yml
Installs Docker CE and Docker Compose with proper user permissions and system configuration.

#### 09-kubernetes-node.yml
Prepares nodes for Kubernetes cluster deployment using kubeadm, including kernel parameters and container runtime.

### Web Services

#### 04-nginx-webserver.yml
Sets up Nginx web server with SSL/TLS support and basic configuration for serving web content.

#### 14-haproxy-loadbalancer.yml
Configures HAProxy for load balancing across multiple backend servers with health checks and statistics.

### Database & Caching

#### 06-mysql-database.yml
Installs MySQL server, creates databases and users, and configures remote access with security settings.

#### 11-redis-cache.yml
Sets up Redis cache server with persistence, performance tuning, and monitoring capabilities.

### Monitoring & Logging

#### 07-monitoring-stack.yml
Deploys Prometheus, Grafana, and Node Exporter for comprehensive system monitoring.

#### 10-log-management.yml
Configures centralized logging with rsyslog, including log rotation and remote log collection.

#### 13-elasticsearch-setup.yml
Installs Elasticsearch for log aggregation with index templates and lifecycle management.

### Backup & Recovery

#### 08-backup-restore.yml
Automated backup solution for system files and databases with retention policies.

### CI/CD & Development

#### 12-gitlab-runner.yml
Installs and registers GitLab Runner for CI/CD pipelines with Docker executor.

### Application Deployment

#### 15-wordpress-deployment.yml
Complete WordPress deployment with Nginx, PHP-FPM, MySQL integration, and automated backups.

## 🚀 Getting Started

1. **Clone the repository:**
   ```bash
   git clone https://github.com/justynroberts/ansiblesamples.git
   cd ansiblesamples
   ```

2. **Create your inventory file:**
   ```bash
   # Copy the example inventory and customize it
   cp inventory.example ~/my-inventory
   # Edit ~/my-inventory with your host details
   ```

3. **Set up your variables (optional):**
   ```bash
   # Copy example group variables if needed
   cp group_vars/all.yml.example ~/my-group-vars.yml
   # Edit ~/my-group-vars.yml with your settings
   ```

4. **Test connectivity:**
   ```bash
   ansible -i ~/my-inventory all -m ping
   ```

## 💻 Usage Examples

### Update all systems
```bash
ansible-playbook -i ~/my-inventory playbooks/01-system-update.yml
```

### Deploy Docker on specific hosts
```bash
ansible-playbook -i ~/my-inventory playbooks/03-docker-install.yml --limit docker-hosts
```

### Set up complete monitoring stack
```bash
ansible-playbook -i ~/my-inventory playbooks/07-monitoring-stack.yml
```

### Deploy WordPress with custom variables
```bash
ansible-playbook -i ~/my-inventory playbooks/15-wordpress-deployment.yml \\
  -e "wordpress_db_password=MySecurePass123" \\
  -e "wordpress_url=https://mysite.com"
```

### Use with external group variables
```bash
ansible-playbook -i ~/my-inventory playbooks/05-security-hardening.yml \\
  -e @~/my-group-vars.yml
```

### Dry run (check mode)
```bash
ansible-playbook -i ~/my-inventory playbooks/05-security-hardening.yml --check
```

### Run with verbose output
```bash
ansible-playbook -i ~/my-inventory playbooks/06-mysql-database.yml -vvv
```

### Using environment variable for inventory
```bash
export ANSIBLE_INVENTORY=~/my-inventory
ansible-playbook playbooks/02-user-management.yml
```

## 📋 Best Practices

1. **Always test in development first**
   - Use check mode (`--check`) to preview changes
   - Test on non-production environments

2. **Use version control**
   - Track all changes to playbooks
   - Use meaningful commit messages

3. **Secure sensitive data**
   - Use Ansible Vault for passwords and keys
   - Never commit plain text credentials

4. **Follow naming conventions**
   - Use descriptive names for variables
   - Maintain consistent formatting

5. **Document your changes**
   - Update README for significant modifications
   - Comment complex tasks in playbooks

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-playbook`)
3. Commit your changes (`git commit -m 'Add amazing playbook'`)
4. Push to the branch (`git push origin feature/amazing-playbook`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

These playbooks are provided as-is. Always review and test thoroughly before using in production environments. Ensure you understand each playbook's actions and adapt them to your specific requirements.

## 📞 Support

For issues, questions, or contributions, please open an issue on GitHub.

---

Made with ❤️ by Justyn Roberts
""")
    print(f"{GREEN}Created README.md{NC}")

def create_quickstart():
    """Create QUICKSTART.md file"""
    with open("QUICKSTART.md", "w") as f:
        f.write("""# Quick Start Guide

This guide will help you get started with the Ansible playbooks in this repository.

## Prerequisites

- Ansible installed on your local machine
- SSH access to target servers
- Your own inventory file with host definitions

## Basic Usage Pattern

All playbooks in this repository follow the same usage pattern:

```bash
ansible-playbook -i <your-inventory-file> playbooks/<playbook-name>.yml
```

## Step-by-Step Example

Let's deploy Docker on your servers as an example:

### 1. Create Your Inventory File

Create a file called `my-inventory` somewhere on your system (e.g., `~/my-inventory`):

```ini
[docker_hosts]
server1.example.com ansible_host=10.0.1.10 ansible_user=ubuntu
server2.example.com ansible_host=10.0.1.11 ansible_user=ubuntu
```

### 2. Test Connection

```bash
ansible -i ~/my-inventory docker_hosts -m ping
```

### 3. Run the Docker Installation Playbook

```bash
ansible-playbook -i ~/my-inventory playbooks/03-docker-install.yml --limit docker_hosts
```

## Common Usage Patterns

### Dry Run (Check Mode)
See what changes would be made without applying them:
```bash
ansible-playbook -i ~/my-inventory playbooks/05-security-hardening.yml --check
```

### Verbose Output
Get detailed output for troubleshooting:
```bash
ansible-playbook -i ~/my-inventory playbooks/01-system-update.yml -v
```

### Override Variables
Pass custom variables at runtime:
```bash
ansible-playbook -i ~/my-inventory playbooks/06-mysql-database.yml \\
  -e "mysql_root_password=MySecurePassword123"
```

### Target Specific Hosts
Run against specific hosts or groups:
```bash
ansible-playbook -i ~/my-inventory playbooks/02-user-management.yml --limit webservers
```

### Use Variables File
Load variables from an external file:
```bash
ansible-playbook -i ~/my-inventory playbooks/15-wordpress-deployment.yml \\
  -e @~/my-wordpress-vars.yml
```

## Playbook Categories

### System Administration
- `01-system-update.yml` - Update system packages
- `02-user-management.yml` - Create users and manage access
- `05-security-hardening.yml` - Basic security configuration

### Infrastructure
- `03-docker-install.yml` - Install Docker
- `04-nginx-webserver.yml` - Set up Nginx
- `09-kubernetes-node.yml` - Prepare Kubernetes nodes

### Databases & Caching
- `06-mysql-database.yml` - MySQL server setup
- `11-redis-cache.yml` - Redis installation

### Monitoring & Logging
- `07-monitoring-stack.yml` - Prometheus & Grafana
- `10-log-management.yml` - Centralized logging
- `13-elasticsearch-setup.yml` - Elasticsearch for logs

### Applications
- `12-gitlab-runner.yml` - GitLab CI/CD runner
- `14-haproxy-loadbalancer.yml` - Load balancer setup
- `15-wordpress-deployment.yml` - WordPress application

## Tips

1. **Always test first**: Use `--check` mode or test on non-production servers
2. **Review variables**: Check each playbook's variables section before running
3. **Use version control**: Keep your inventory and variables in a private git repository
4. **Secure sensitive data**: Use Ansible Vault for passwords and secrets

## Need Help?

- Check the main [README.md](README.md) for detailed documentation
- Review individual playbook files for specific requirements
- Open an issue on GitHub for questions or problems
""")
    print(f"{GREEN}Created QUICKSTART.md{NC}")

def main():
    """Main function"""
    print(f"{BLUE}=== Ansible Samples Repository Setup ==={NC}")
    print()
    
    # Create directory structure
    create_directory_structure()
    
    # Create all files
    create_gitignore()
    create_ansible_cfg()
    create_inventory_example()
    create_group_vars()
    create_readme()
    create_quickstart()
    
    # Create first playbook as example
    create_playbook_01()
    
    # Initialize git repository
    print(f"{GREEN}Initializing git repository...{NC}")
    os.system("git init")
    
    print()
    print(f"{BLUE}=== Setup Complete! ==={NC}")
    print()
    print(f"{GREEN}Repository created at: {BASE_DIR}{NC}")
    print()
    print(f"{YELLOW}Note: Only the first playbook has been created.{NC}")
    print(f"{YELLOW}You'll need to manually create the remaining 14 playbooks from the artifacts.{NC}")
    print()
    print("Next steps:")
    print(f"1. cd {BASE_DIR}")
    print("2. Copy the remaining playbook content from the artifacts to playbooks/")
    print("3. git add .")
    print("4. git commit -m 'Initial commit: Ansible playbook samples'")
    print("5. git remote add origin https://github.com/justynroberts/ansiblesamples.git")
    print("6. git push -u origin main")

if __name__ == "__main__":
    main()