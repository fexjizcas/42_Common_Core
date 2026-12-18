*This project has been created as part of the 42 curriculum by fejimene.*

# Born2beRoot

## Description

**Born2beRoot** is a 42 system administration and virtualization project aimed at setting up, securing, and managing a first Linux server inside a virtual machine from scratch. The server is built with **Debian** on **VirtualBox** with no graphical interface, hardened security rules, logical volume management (LVM), and an automated system monitoring script.

The goal is to understand core sysadmin concepts—virtualization, disk partitioning, user/privilege management, remote access, firewalls, password policies, and task scheduling—while maintaining a minimal, reproducible, and secure server environment.

## Instructions

This project does not require compilation. It consists of a configured virtual machine and a `signature.txt` file containing the SHA-1 hash of the virtual disk image (`.vdi`).

### Prerequisites
* VirtualBox installed on the host machine.
* A Debian netinst ISO image (used only during the initial installation).
* An SSH client on the host.

### Running & Connecting
1. **Launch the VM:** Open VirtualBox, select the Born2beRoot virtual machine, and start it.
2. **Port forwarding:** Ensure a NAT port-forwarding rule maps host port `4242` to guest port `4242` (TCP) inside VirtualBox network settings.
3. **Log in via SSH** from the host terminal:
   ```bash
   ssh <your_username>@localhost -p 4242
   ```
4. **Verify the VM signature** (before turning in or during evaluation, with the VM powered off):
   * `shasum <path_to_vm_disk>.vdi`

   Compare the resulting hash against the contents of `signature.txt` in this repository.

## Project Description

### Operating System Choice: Debian
This setup uses **Debian** (stable, minimal CLI installation without a desktop environment). Debian was chosen for its lightweight footprint, extensive documentation, beginner-friendly tooling (`apt`, `UFW`, `AppArmor`), and massive community support—making it ideal for a first server deployment. Its main trade-off compared to enterprise Red Hat derivatives is slightly older stable package versions and less focus on strict RHEL-style mandatory access control workflows.

### Main Design Choices
* **Partitioning (LVM):** Configured using Logical Volume Manager on top of an encrypted partition so volumes can be resized flexibly. Separate logical volumes isolate critical mount points (e.g., `/`, `/home`, `/var`, `/srv`, `/tmp`, `/var/log`, and `swap`—including extra space/partitioning adjustments if implementing the bonus setup).
* **User & Group Management:** Root login over SSH is disabled. A dedicated non-root user belongs to both the `sudo` and `user42` groups, enforcing least-privilege administration.
* **Security Policies:**
  * **SSH:** Configured on port **`4242`** only, with `PermitRootLogin no`.
  * **Firewall (UFW):** Enabled with default deny policies for incoming traffic, allowing only required ports (port `4242` for SSH, plus `80` if running the optional bonus web server).
  * **AppArmor:** Kept active to enforce path-based Mandatory Access Control profiles on system services.
  * **Sudo Policy:** Hardened rules limiting authentication attempts, recording sudo inputs/outputs in `/var/log/sudo/`, enforcing TTY mode, restricting `secure_path`, and showing a custom error message on wrong passwords.
  * **Password Policy:** Enforced expiration rules via `/etc/login.defs` (maximum age, minimum age, warning days) and complexity rules via PAM (`pwquality`).
* **Services Installed:**
  * **Core:** `openssh-server`, `ufw`, `sudo`, `apparmor`, and `cron` (running a custom shell monitoring script every 10 minutes that broadcasts system metrics via `wall`).
  * **Optional Bonus (covered in the guide):** `Lighttpd`, `MariaDB`, `PHP`, and `WordPress`.

### Technical Comparisons

#### Debian vs Rocky Linux
| Aspect | Debian | Rocky Linux |
| :--- | :--- | :--- |
| **Ecosystem / Base** | Independent community distribution | Downstream binary-compatible RHEL rebuild |
| **Package Manager** | `apt` / `dpkg` (`.deb`) | `dnf` / `rpm` (`.rpm`) |
| **Default MAC System** | AppArmor | SELinux |
| **Default Firewall Tool** | UFW (commonly used) | firewalld |
| **Advantages** | Lightweight, huge community & docs, gentle learning curve, broad software availability | Enterprise-grade alignment with RHEL, long-term stability, native SELinux/firewalld tooling |
| **Disadvantages** | Conservative (older) package versions in stable releases | Slightly steeper learning curve for newcomers, heavier defaults |

#### AppArmor vs SELinux
| Aspect | AppArmor | SELinux |
| :--- | :--- | :--- |
| **Access Control Model** | Path-based (rules apply to file paths) | Label/context-based (metadata stored on inodes) |
| **Complexity** | Easier to read, write, and debug profiles | More granular and powerful, steeper learning curve |
| **Default On** | Debian, Ubuntu | Rocky Linux, Fedora, RHEL |
| **Portability / Rename Behavior** | Rules depend on file path | Security contexts persist even if files are moved |

#### UFW vs firewalld
| Aspect | UFW (Uncomplicated Firewall) | firewalld |
| :--- | :--- | :--- |
| **Design Focus** | Simplicity and fast host-based rule setup | Dynamic management via network zones |
| **Backend** | Frontend for `iptables` / `nftables` | Manages `nftables` (or `iptables` on older systems) |
| **Rule Changes** | Simple commands (`allow`/`deny`); reloads ruleset cleanly | Separates runtime vs `--permanent` configurations, supports dynamic updates without dropping connections |
| **Default On** | Commonly installed on Debian / Ubuntu | Rocky Linux, Fedora, RHEL |

#### VirtualBox vs UTM
| Aspect | VirtualBox | UTM |
| :--- | :--- | :--- |
| **Platform Support** | Windows, Linux, macOS (best on x86_64) | macOS and iOS (built on QEMU) |
| **Architecture Handling** | Primarily x86_64 virtualization (limited on Apple Silicon) | Native virtualization on Apple Silicon (ARM64) plus x86_64 emulation |
| **Ease of Use & Tooling** | Mature UI, snapshots, easy NAT port-forwarding, widely used in 42 guides | Clean macOS-native interface, great for Apple Silicon Macs |
| **Trade-offs** | Less ideal performance on ARM-based Macs | Smaller ecosystem of Born2beRoot walkthroughs com

## Resources

### References
* [Debian Documentation](https://www.debian.org/doc/) — Official Debian manuals and administration guides.
* [Oracle VirtualBox Manual](https://www.virtualbox.org/manual/) — Virtual machine setup, networking, and snapshot documentation.
* [Debian Manpages](https://manpages.debian.org/) — Official manuals for `sudoers`, `sshd_config`, `ufw`, `crontab`, `login.defs`, and `lvm`.
* [AppArmor Documentation](https://gitlab.com/apparmor/apparmor/-/wikis/Documentation) — Official AppArmor wiki and profile documentation.

### AI Usage
AI (Gemini) was used specifically for documentation tasks:
* Structuring, drafting, and condensing this `README.md` to comply with the 42 curriculum README requirements.
* Summarizing the technical comparisons (Debian vs Rocky Linux, AppArmor vs SELinux, UFW vs firewalld, VirtualBox vs UTM).
* Organizing standard Born2beRoot verification commands into a reference checklist at the end of this file.

## Evaluation & Verification Commands

Run these commands inside the VM (unless noted as **Host**) to verify that every requirement is configured properly:

### Check no graphical interface
```bash
ls /usr/bin/*session
```

### Check UFW
```bash
# Check that the UFW service is in use
sudo ufw status
sudo service ufw status
```

### Check SSH service
```bash
# Check that the SSH service is in use
sudo service ssh status
```

### Check OS
```bash
# Check that you are using the Debian or Centos operating system
uname --kernel-version
```

### Check user and group
```bash
# Check that your user is within the "sudo" and "user42" groups
getent group sudo user42
```

### Add user and check password policy
```bash
# Create a new user and show that it follows the password policy we have created
sudo adduser name_user
```

### Check group creation
```bash
# We create a new group named "evaluating"
sudo addgroup evaluating
```

### Check adding to group
```bash
# We add the new user to the new group
sudo adduser name_user evaluating
```

### Check hostname
```bash
# Check that the machine's hostname is correct login42
hostname
```

### Check change hostname
```bash
# Modify hostname to replace your login with other
sudo nano /etc/hostname

# replace our login with the new one
sudo nano /etc/hosts

# Finally reboot the machine
sudo reboot

# check with this command
hostname
```

### Check all partitions
```bash
# Check that all partitions are as indicated in the subject
lsblk
```

### Check sudo
```bash
# Check that sudo is installed
which sudo
```

### Check add user to sudo group
```bash
# Add the new user to the sudo group
sudo adduser name_user sudo

# Check that it is within the group
getent group sudo
```

### Check sudo rules
```bash
# Show the application of the rules imposed for sudo by the subject
nano /etc/sudoers.d/sudo_config
```

### Check sudo logs
```bash
# Show that the path /var/log/sudo/ exists and contains at least one file
cd
cd /var/log/sudo
ls
cat sudo_config
```

### Check UFW advanced
```bash
# Check that the UFW program is installed on the virtual machine
dpkg -s ufw

# check that it works correctly
sudo service ufw status
```

### Check UFW active rules
```bash
# List the active rules in UFW
sudo ufw status numbered
```

### Check rule creation
```bash
# Create a new rule for port 8080
sudo ufw allow 8080

# To delete the rule
sudo ufw delete num_rule
```

### Check SSH advanced
```bash
# To see if ssh is present
which ssh

# To see if is running
sudo service ssh status
```

### Check SSH usage
```bash
# We try to connect over ssh
ssh root@localhost -p 4241
```

### Check crontab of script
```bash
# We run the following command to modify the crontab file
sudo crontab -u root -e
```