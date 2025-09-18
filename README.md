# Password Manager
A simple desktop password manager built with Python and Tkinter. It lets you:
- Generate strong passwords and automatically copy them to your clipboard
- Save website credentials (email/username + password) to a local JSON file
- Search saved credentials by website

Note: This project is for educational purposes. See Security Notes below before using it for real credentials. I'm working on version with cryptography

### Features
- Password generator using letters, numbers, and symbols
- Clipboard support via pyperclip
- Add and search credentials via a clean multi-screen UI
- Local JSON storage with a straightforward data structure
- Friendly dialogs for validation and confirmation

### Installation
1. Clone the repository: 
   - git clone https://github.com/korn3l/password-manager.git
   - cd password-manager
2. Create and activate a virtual environment:
    - python -m venv .venv
    - Windows: .venv\Scripts\activate
    - macOS/Linux: source .venv/bin/activate
3. Install requirements
    - pip install -r requirements.txt

### Running the App
- pyton password_manager.py

## Usage

### Home
- Choose Add New Password to create a new entry
- Choose Search Password to find an existing entry by website

### Add a new password
- Enter Website and Email/Username
- Click Generate Password to auto-generate a strong password (it will be copied to your clipboard)
- Click Add. You’ll be asked to confirm the details. On OK, the credentials are saved to data.json

### Search for password
- Enter the Website name (as saved)
- Click Search to see the Email and Password in a popup

## Data Storage
Credentials are saved to a JSON file in the repository root: data.json

### Data fomrat:
{
    "example.com": {
        "email": "user@example.com",
        "password": "P@ssw0rd123!"
    },
    "another-site": {
        "email": "name@domain.com",
        "password": "Zx!9k&7A"
    }
}
- If data.json doesn’t exist, it will be created.
- If the existing JSON is invalid, the app starts with an empty dataset.