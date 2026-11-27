from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from plyer import notification
from datetime import datetime, timedelta
import time
import re
import winsound

URL = "https://spaces.hsg.uci.edu/spaces?lid=18801&gid=39843"
CHECK_INTERVAL = 60  # 1 minutes

# Track which rooms were already notified as booked
last_booked = {}

def send_notification(title, message):
    notification.notify(
        title=title,
        message=message
    )
    winsound.Beep(500, 2000)
    print(f'{title}: {message}')

def parse_time(title):
    """Extract start time from the title string"""
    match = re.search(r"(\d{1,2}:\d{2}[APM]{2})", title)
    if match:
        return datetime.strptime(match.group(1), "%I:%M%p")
    return None

def extract_room(title):
    """Extract room name from the title string"""
    parts = title.split(" - ")
    if len(parts) >= 2:
        return parts[1].strip()  # room name
    return "Unknown Room"

def group_times(times):
    """Group consecutive times into ranges (assuming 15 min intervals)"""
    if not times:
        return []
    times.sort()
    ranges = []
    start = times[0]
    end = times[0]
    for t in times[1:]:
        if t == end + timedelta(minutes=15):
            end = t
        else:
            ranges.append((start, end))
            start = t
            end = t
    ranges.append((start, end))
    return ranges

def check_booking(initial=False):
    global last_booked

    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)
    driver.get(URL)

    # Wait until at least one event loads
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "fc-timeline-event"))
    )

    events = driver.find_elements(By.CLASS_NAME, "fc-timeline-event")

    if initial:
        # Only print a single message at startup
        print(f"Connection successful! Found {len(events)} rooms.")

    # Organize booked times per room
    booked_times = {}
    for event in events:
        classes = event.get_attribute("class")
        title = event.get_attribute("title")
        if "s-lc-eq-checkout" in classes:
            room = extract_room(title)
            t = parse_time(title)
            if t:
                booked_times.setdefault(room, []).append(t)

    # Notify per room for newly booked times
    for room, times in booked_times.items():
        last_times = last_booked.get(room, set())
        new_times = set(times) - last_times

        if new_times:
            # Group consecutive times
            ranges = group_times(list(new_times))
            messages = []
            for start, end in ranges:
                if start == end:
                    messages.append(start.strftime("%I:%M%p"))
                else:
                    messages.append(f"{start.strftime('%I:%M%p')} - {end.strftime('%I:%M%p')}")
            send_notification(f"{room} Booked", "\n".join(messages))

        # Update last_booked
        last_booked[room] = set(times)

    driver.quit()

if __name__ == "__main__":
    # Initial connection check
    check_booking(initial=True)

    # Loop forever every CHECK_INTERVAL seconds
    while True:
        check_booking()
        time.sleep(CHECK_INTERVAL)