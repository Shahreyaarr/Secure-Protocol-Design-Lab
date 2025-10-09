# network-lab-demo
**Network Lab Demo — Physical & Data Link Layer**

This is a small, instructor-friendly project for Week-1 lab of *Network Security & Cryptography*.
It detects the host MAC address, constructs a simple Ethernet-like frame, computes CRC32,
simulates a single-bit error and shows CRC-based error detection.

## Files
- `demo_mac_frame.py` — main demo script (runnable with Python 3).
- `run.sh` — convenience script to run the demo.
- `LICENSE` — MIT License.
- `.gitignore` — ignores typical files.

## How to run locally
1. Ensure you have Python 3 installed.
2. Make script executable (optional): `chmod +x demo_mac_frame.py`
3. Run: `python3 demo_mac_frame.py`

## Upload to GitHub
1. Create a new repository on GitHub (e.g., `network-lab-demo`).
2. Locally:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Network lab demo"
   git branch -M main
   git remote add origin https://github.com/<your-username>/network-lab-demo.git
   git push -u origin main
   ```

## Notes for instructors / students
- The demo uses only Python standard library.
- UUID MAC detection may return a locally generated value on some systems (e.g., VMs).
- The script is intentionally simple and written in a clean, readable style suitable for labs.
