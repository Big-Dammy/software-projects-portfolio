# Ticket Booking & QR Check-In

Core logic for event ticketing: tiered pricing (General / VIP / Early
Bird), capacity control, unique ticket codes ready to encode as QR
codes, and door check-in that succeeds exactly once per ticket.

## Run
```bash
python3 tickets.py
python3 -m unittest -v
```
Standard library only. A production version adds payments, a database,
QR image generation and a scanner front end around this core.
