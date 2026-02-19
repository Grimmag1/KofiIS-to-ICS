## Setup

1. Clone the repository
2. Create virtual environment: `python -m venv venv`
3. Activate: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Configure the code based on your credentials

## Creating .env File
Create a file named `.env` in the project root directory with the following content:
```env
LOGIN=your_username
PASSWORD=your_password
```

If you don't want to create `.env` file:
1. Open `main.py`
2. At the bottom of the file, follow the instructions to hardcode your credentials

## Usage

Run `python main.py` to generate `shifts.ics` calendar file.