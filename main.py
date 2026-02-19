import os
from dotenv import load_dotenv
from datetime import datetime
import requests
from bs4 import BeautifulSoup
from icalendar import Calendar, Event
from zoneinfo import ZoneInfo

def createCalendar(login_url, payload):
    session = requests.Session()
    response = session.post(login_url, data=payload)
    if response.status_code == 200 and "Burza" in response.text:
        print("Logged in successfully!")
        shifts = parseWorkhours(response.content)
        createICSFile(shifts)
    else:
        print("Failed to log in. Check your credentials or the login URL.")
    session.close()

def parseWorkhours(input):
    soup=BeautifulSoup(input, 'html.parser')
    shifts = []

    rows = soup.find_all('tr', class_=['sudy', 'lichy'])

    for row in rows:
        cells = row.find_all('th')
        if len(cells) >= 5:
            shift = {
                'date': cells[0].text.strip(),
                'day': cells[1].text.strip(),
                'position': cells[2].text.strip(),
                'time_from': cells[3].text.strip(),
                'time_to': cells[4].text.strip()
            }
            shifts.append(shift)

    return shifts

def createICSFile(shifts):
    cal = Calendar()
    cal.add('prodid', '-//My Shifts//mxm.dk//')
    cal.add('version', '2.0')
    
    tz = ZoneInfo('Europe/Prague')
    
    for shift in shifts:
        event = Event()
        date = datetime.strptime(shift['date'], '%d.%m.%Y')
        time_from = datetime.strptime(shift['time_from'], '%H:%M').time()
        time_to = datetime.strptime(shift['time_to'], '%H:%M').time()

        start_datetime = datetime.combine(date, time_from, tzinfo=tz)
        end_datetime = datetime.combine(date, time_to, tzinfo=tz)

        event.add('summary', shift['position'])
        event.add('dtstart', start_datetime)
        event.add('dtend', end_datetime)
        event.add('dtstamp', datetime.now(tz))
        
        cal.add_component(event)
    
    with open('shifts.ics', 'wb') as f:
        f.write(cal.to_ical())

if __name__ == "__main__":

    # Load environment variables from .env file
    # Make sure to create a .env file with LOGIN and PASSWORD variables
    # Comment out the following lines if you want to use hardcoded credentials instead
    load_dotenv()
    login_url = "https://is.kofikofi.cz/"
    payload = {
        'login': str(os.getenv('LOGIN')),
        'heslo': str(os.getenv('PASSWORD')),
        'ok': 'Přihlásit se'
    }
    createCalendar(login_url, payload)

    # Uncomment the following block to use hardcoded credentials instead of environment variables
    # Note: Hardcoding credentials is not recommended for security reasons. Use environment variables or a secure vault in production.
    """
    # Example usage with hardcoded credentials
    login_url = "https://is.kofikofi.cz/
    payload = {
        'login': 'your_username',
        'heslo': 'your_password',
        'ok': 'Přihlásit se'
    }
    createCalendar(login_url, payload)
    """