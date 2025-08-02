# Ansible Playbook Samples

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
ansible-playbook -i ~/my-inventory playbooks/15-wordpress-deployment.yml \
  -e "wordpress_db_password=MySecurePass123" \
  -e "wordpress_url=https://mysite.com"
```

### Use with external group variables
```bash
ansible-playbook -i ~/my-inventory playbooks/05-security-hardening.yml \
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
