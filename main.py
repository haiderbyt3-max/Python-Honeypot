
from honeypot import PythonHoneypot


def main():
    print("=" * 45)
    print("       PYTHON HONEYPOT SYSTEM")
    print("       Defensive Monitoring Tool")
    print("=" * 45)

    honeypot = PythonHoneypot()
    honeypot.start()


if __name__ == "__main__":
    main()
