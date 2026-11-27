# UCI Study Room Tracker

A Python-based monitoring tool that tracks study room bookings on the University of California, Irvine (UCI) reservation website and sends desktop notifications when newly booked time slots are detected.

## Features

- Automated monitoring using headless Chrome and Selenium.
- Configurable 60-second polling interval.
- Extracts room names and reservation times using string parsing and regular expressions.
- Groups consecutive 15-minute time slots.
- Tracks previously detected bookings to reduce duplicate notifications.
- Provides desktop notifications and audible alerts on Windows.

## Technologies

Python, Selenium, Plyer, regular expressions, and Windows winsound.

## Setup

1. Install Python 3 and Google Chrome on Windows.
2. Clone or download this repository.
3. Install the dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Run the script:

   ```bash
   python study_room_bot.py
   ```

## Configuration

Modify `URL` to select the reservation page and `CHECK_INTERVAL` to change the polling delay in seconds. Press Ctrl+C to stop monitoring.

## Known Limitations

- Windows-specific due to the use of `winsound`.
- Detects newly observed bookings, not newly available rooms, and does not make reservations automatically.
- Existing bookings may trigger notifications on startup.
- Booking history is stored in memory and resets when the script restarts.
- Changes to the reservation website's HTML or temporary connection failures may interrupt monitoring.

## Responsible Use

Respect the reservation website's policies and rate limits. This is an independent personal project and is not affiliated with UCI.
