\# Attack-to-Detection Simulation Project



\## Overview

This project demonstrates how suspicious authentication behavior can be

simulated and detected using defensive, rule-based logic.



Rather than attacking real systems, the project safely generates synthetic

log data to model attacker behavior and applies detection rules similar to

those used in Security Operations Centers (SOC).



---



\## Simulation

The simulation generates:

\- Normal user login behavior

\- Rapid failed login attempts from a single IP

\- Patterns resembling brute-force attacks



---



\## Detection Logic

\- Filters failed authentication attempts

\- Correlates IP addresses and usernames

\- Flags high-frequency failures

\- Assigns severity and threat labels



---



\## Tools Used

\- Python

\- Pandas

\- CSV log analysis



---



\## Outcome

The project successfully demonstrates how attack patterns appear in logs

and how they can be detected using structured analysis.



---



\## Disclaimer

This project is purely defensive and educational.

No real systems or networks are attacked.





