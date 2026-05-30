#!/usr/bin/env python3
import os
import subprocess

base_path = "./"
sub_dirs = ["set2_security", "set2_crypto", "set2_audit", "set2_limits", "set2_users", "set2_variable_template", "set2_local_invocation"]

for folder in sub_dirs:
    target = os.path.join(base_path, folder)
    os.makedirs(target, exist_ok=True)
    subprocess.run(["git", "init"], cwd=target, capture_output=True)
    
    if folder == "set2_security":
        with open(os.path.join(target, "user_list.yaml"), "w") as f:
            f.write("---\n# Existing file\n")
        with open(os.path.join(target, "inventory"), "w") as f:
            f.write("\n")
            
    elif folder == "set2_crypto":
        with open(os.path.join(target, "alias.yml"), "w") as f:
            f.write("---\n- name: Set2 Crypto Playbook\n  hosts: all\n  tasks:\n    - name: Enforce encryption parameters\n      ansible.builtin.copy:\n        content: 'Ciphers aes256-ctr'\n        dest: /etc/ssh/sshd_config.d/01-compliance.conf\n")
            
    elif folder == "set2_audit":
        with open(os.path.join(target, "content.yaml"), "w") as f:
            f.write("---\n- name: Compliance Enforcement\n  hosts: all\n  tasks:\n    - name: Process PCI gate\n      ansible.builtin.copy:\n        content: 'Hello from PCI'\n        dest: /var/www/html/index.html\n    - name: Process HIPAA gate\n      ansible.builtin.copy:\n        content: 'Hello from HIPAA'\n        dest: /var/www/html/index.html\n")

    elif folder == "set2_variable_template":
        with open(os.path.join(target, "inventory.py"), "w") as f:
            f.write("#!/usr/bin/env python3\nimport json\nprint(json.dumps({'all': {'hosts': ['localhost']}, '_meta': {'hostvars': {}}}))\n")
        os.chmod(os.path.join(target, "inventory.py"), 0o755)

print("[SUCCESS] Set 2 Practice Workspace Generated.")
