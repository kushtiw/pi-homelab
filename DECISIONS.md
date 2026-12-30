\# Decisions



\## 001: Boot from microSD first, move to SSD later (2026-12-23)

\*\*Why:\*\* The SATA-to-USB adapter hadn't arrived and the SSD was untested. With no monitor, I wanted as few unknowns as possible on the first boot.

\*\*Tradeoff:\*\* microSD is slower and wears out faster under constant writes, and I'll have to migrate later.

\*\*Revisit when:\*\* The adapter arrives. Move before Phase 3, when the database starts writing to disk.



\## 002: Raspberry Pi OS Lite over Ubuntu Server (2026-12-23)

\*\*Why:\*\* It's made by Raspberry Pi for this hardware, and Lite has no desktop, so it idles at 228 MiB of RAM. It's Debian-based, so the Linux skills carry over.

\*\*Tradeoff:\*\* Ubuntu Server is a more recognized name in industry.

\*\*Revisit when:\*\* A tool I need only supports Ubuntu.



\## 003: SSH with keys only, no passwords or root login (2026-12-23)

\*\*Why:\*\* Bots can guess passwords but can't realistically guess a key. Logging in as my own user with sudo also records who ran admin commands.

\*\*Tradeoff:\*\* If I lose my laptop or key, I can't log in remotely.

\*\*Revisit when:\*\* I need access from a second device. Add a separate key for it.

\## 004: FastAPI over Spring Boot (2026-12-30)

\*\*Why:\*\* I can build the API faster in Python and spend more time on deployment, monitoring and load testing, which are the focus of this project.

\*\*Tradeoff:\*\* Less practice with Java, which many banks use.

\*\*Revisit when:\*\* Load testing shows Python itself is the bottleneck.

