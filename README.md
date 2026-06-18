# Local Infrastructure Discovery & Access Control Interface

A low-level Python administration tool designed for IT System Support Engineers to perform live ICMP network mapping, dynamic host-centric packet sweeps, and administrative access control simulations on local area networks (LAN/Wi-Fi).

## 🛠️ Core Capabilities
- **Automated Socket Detection:** Dynamically resolves the active host gateway network interface IP.
- **Dynamic Host Sweep:** Executes targeted multi-node pings directly interacting with the Windows subsystem.
- **Access Control Simulator (ACL):** Demonstrates Layer 2 / Layer 3 hardware blocking flow via administrative terminal inputs.
- **JSON Registry Logging:** Compiles active discovery metrics into structured JSON asset logs.

## 📁 Files Included
- `scanner.py` - Core network scanning and console management code.
- `network_assets.json` - Immutable logs containing active device hardware mapping.

## 🚀 How to Execute
1. Open Command Prompt as Administrator.
2. Navigate to folder: `cd /d D:\project\Network-Scanner`
3. Execute: `python scanner.py`