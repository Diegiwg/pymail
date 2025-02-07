# PyMail

PyMail is a lightweight Python library for interacting with Gmail using the POP3 protocol. It allows you to connect to a Gmail mailbox, retrieve emails, and filter messages by sender or subject.

## Features

- Load environment variables from a `.env` file.
- Establish a secure connection to a POP3 mailbox.
- Retrieve and list emails.
- Search for emails by sender or subject.
- Gracefully handle connection errors.

## Requirements

- Python 3.7+
- A Gmail account with POP3 access enabled.
- Required environment variables set in a `.env` file.

## Installation

```sh
pip install python-dotenv
```

## Setup

Create a `.env` file in the project directory with the following variables:

```
POP3_SERVER=pop.gmail.com
POP3_PORT=995
EMAIL_ACCOUNT=your-email@gmail.com
EMAIL_PASSWORD=your-app-password
```

> **Note:** It is recommended to use an [App Password](https://support.google.com/accounts/answer/185833) instead of your actual email password for security reasons.

## Usage

### Connecting to the Mailbox

```python
from PyMail import load_environment, get_mailbox, close_mailbox

env = load_environment()
mailbox = get_mailbox(env)
print("Connected successfully!")
close_mailbox(mailbox)
```

### Checking Email Count

```python
from PyMail import test_connection

test_connection(mailbox)
```

### Searching Emails

```python
from PyMail import get_email_by_sender_or_subject

# Search by sender
get_email_by_sender_or_subject(mailbox, sender="example@example.com")

# Search by subject
get_email_by_sender_or_subject(mailbox, subject="Invoice")
```

## Running the Script

You can run the script directly to test the connection and list emails:

```sh
python PyMail.py
```

## Error Handling

If required environment variables are missing, the script will raise an error and list the missing variables. If there are connection issues, an error message will be displayed before exiting.
