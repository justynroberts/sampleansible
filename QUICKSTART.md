# Quick Start Guide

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
ansible-playbook -i ~/my-inventory playbooks/06-mysql-database.yml \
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
ansible-playbook -i ~/my-inventory playbooks/15-wordpress-deployment.yml \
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
