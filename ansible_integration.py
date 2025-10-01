import os
import tempfile
import yaml
import platform

# Check if we're on Windows and handle ansible-runner import
ANSIBLE_AVAILABLE = False
try:
    if platform.system() != 'Windows':
        import ansible_runner
        ANSIBLE_AVAILABLE = True
    else:
        raise ImportError("ansible-runner not supported on Windows")
except ImportError:
    print("Warning: ansible-runner not available. Ansible integration will be mocked.")

class AnsibleIntegration:
    def __init__(self):
        self.playbooks_dir = os.path.join(os.path.dirname(__file__), 'playbooks')
        os.makedirs(self.playbooks_dir, exist_ok=True)
        self.create_sample_playbooks()

    def create_sample_playbooks(self):
        # Create sample Ansible playbooks for common network tasks

        # Playbook for device reconfiguration
        reconfig_playbook = {
            'name': 'Network Device Reconfiguration',
            'hosts': 'network_devices',
            'tasks': [
                {
                    'name': 'Update device configuration',
                    'ios_config': {
                        'lines': [
                            'interface GigabitEthernet0/1',
                            'description Updated by AI Agent',
                            'no shutdown'
                        ]
                    }
                }
            ]
        }

        # Playbook for device restart
        restart_playbook = {
            'name': 'Device Restart',
            'hosts': 'network_devices',
            'tasks': [
                {
                    'name': 'Restart network device',
                    'ios_command': {
                        'commands': 'reload'
                    }
                }
            ]
        }

        # Playbook for routing optimization
        routing_playbook = {
            'name': 'Routing Optimization',
            'hosts': 'routers',
            'tasks': [
                {
                    'name': 'Update routing configuration',
                    'ios_config': {
                        'lines': [
                            'ip route 0.0.0.0 0.0.0.0 GigabitEthernet0/0',
                            'router ospf 1',
                            'network 192.168.1.0 0.0.0.255 area 0'
                        ]
                    }
                }
            ]
        }

        playbooks = {
            'reconfigure.yml': reconfig_playbook,
            'restart.yml': restart_playbook,
            'optimize_routing.yml': routing_playbook
        }

        for filename, content in playbooks.items():
            with open(os.path.join(self.playbooks_dir, filename), 'w') as f:
                yaml.dump(content, f)

    def run_playbook(self, playbook_name, inventory=None, extravars=None):
        """
        Run an Ansible playbook
        """
        if not ANSIBLE_AVAILABLE:
            # Mock implementation for Windows
            return {
                'success': True,
                'status': 'mock_successful',
                'output': f"Mock: Playbook {playbook_name} would have been executed on {platform.system()}"
            }

        playbook_path = os.path.join(self.playbooks_dir, f"{playbook_name}.yml")

        if not os.path.exists(playbook_path):
            raise FileNotFoundError(f"Playbook {playbook_name} not found")

        # Create temporary inventory if not provided
        if inventory is None:
            inventory_content = """
[network_devices]
device1 ansible_host=192.168.1.1 ansible_user=admin ansible_password=password

[routers]
router1 ansible_host=192.168.1.2 ansible_user=admin ansible_password=password
"""
            with tempfile.NamedTemporaryFile(mode='w', suffix='.ini', delete=False) as f:
                f.write(inventory_content)
                inventory_path = f.name
        else:
            inventory_path = inventory

        try:
            # Run the playbook
            result = ansible_runner.run(
                playbook=playbook_path,
                inventory=inventory_path,
                extravars=extravars or {},
                quiet=True
            )

            return {
                'success': result.status == 'successful',
                'status': result.status,
                'output': result.stdout.read() if hasattr(result.stdout, 'read') else str(result.stdout)
            }
        except Exception as e:
            return {
                'success': False,
                'status': 'error',
                'output': str(e)
            }
        finally:
            if inventory is None:
                os.unlink(inventory_path)

    def trigger_action(self, action_type, device_info=None):
        """
        Trigger specific Ansible actions based on RL agent decisions
        """
        action_mapping = {
            1: 'reconfigure',  # Reconfigure
            2: 'restart',      # Restart device
            3: 'optimize_routing',  # Optimize routing
            4: 'reconfigure'   # General playbook trigger
        }

        if action_type in action_mapping:
            playbook = action_mapping[action_type]
            result = self.run_playbook(playbook, extravars=device_info)
            return result
        else:
            return {
                'success': False,
                'status': 'invalid_action',
                'output': f"No playbook defined for action type {action_type}"
            }

    def get_available_playbooks(self):
        """
        Get list of available playbooks
        """
        return [f.replace('.yml', '') for f in os.listdir(self.playbooks_dir) if f.endswith('.yml')]