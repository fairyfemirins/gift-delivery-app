# Gift Delivery App

**Open-source "Uber for gifts" — send personal gifts via local couriers.**

## Problem
People want to send personal gifts but live too far away. Existing solutions focus on business customization, not peer-to-peer gifting.

## Solution
A minimal Flask + SQLite app to:
- Submit gift requests
- Track delivery status
- Connect senders with local couriers

## Features
- User registration
- Gift submission form
- Delivery tracking
- SQLite backend

## Quickstart
```bash
# Clone the repo
git clone https://github.com/femirins/gift-delivery-app.git
cd gift-delivery-app

# Set up virtualenv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run the app
python app.py
```

Visit `http://127.0.0.1:5000` in your browser.

## Tech Stack
- **Backend**: Flask
- **Database**: SQLite
- **Frontend**: HTML/CSS (Bootstrap-ready)

## Roadmap
- [ ] Courier matching algorithm
- [ ] Payment integration
- [ ] Mobile app (React Native)

## License
MIT