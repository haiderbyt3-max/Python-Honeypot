
# Python Honeypot

A lightweight defensive cybersecurity tool built with Python to monitor incoming TCP connections and log suspicious connection attempts.

## Features

- TCP connection monitoring
- Source IP address logging
- Connection timestamp recording
- Automatic CSV report generation
- Connection attempt counter
- Configurable host and port
- Graceful server shutdown
- Automated unit testing

## Technologies Used

- Python 3.12
- Socket Programming
- CSV
- Threading-ready architecture
- Unit Testing

## Project Structure

```text
Python-Honeypot/
│
├── main.py
├── honeypot.py
├── logger.py
├── config.py
├── test_honeypot.py
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

## Installation

Clone the repository:

```bash
git clone https://github.com/haiderbyt3-max/Python-Honeypot.git
```

Navigate to the project:

```bash
cd Python-Honeypot
```

No external dependencies are required.

## Usage

Start the honeypot:

```bash
python main.py
```

Run unit tests:

```bash
python -m unittest test_honeypot.py -v
```

## Logging

Connection information is automatically recorded in `connections.csv`.

Recorded information includes:

- Timestamp
- IP Address
- Source Port
- Connection Status

## Security Notice

This project is designed for defensive cybersecurity education and authorized local testing.

- Runs on localhost by default.
- Does not collect passwords or credentials.
- Does not perform unauthorized access.
- Connection logs should be handled responsibly.

## Author

**Haider Ali**

Python Developer | Ethical Cybersecurity Learner

GitHub: https://github.com/haiderbyt3-max

## License

MIT License
