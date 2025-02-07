"""
This module contains functions for interacting with Gmail using the POP3 protocol.
"""

from email.parser import Parser
from email.policy import default
from os import environ
from poplib import error_proto, POP3_SSL
from typing import Optional

from dotenv import load_dotenv


class Environment:
    """
    Class to hold environment variables as attributes.
    """

    POP3_SERVER: str
    POP3_PORT: int
    EMAIL_ACCOUNT: str
    EMAIL_PASSWORD: str


def load_environment() -> Environment:
    """
    Load content from working directory `.env` file, if any, and override
    environment vars accessible via `os.environ`.

    This way we can run tests in CI (or any environment) without
    a `.env` file and the values will be read from the system env vars.

    Returns:
        Environment: An object containing the loaded environment variables.

    Raises:
        RuntimeError: If any required environment variables are missing.
    """

    load_dotenv(override=True)

    environment = Environment()

    missing_variables = []
    for var in Environment.__annotations__.keys():
        if var not in environ:
            missing_variables.append(var)
            continue

        setattr(environment, var, environ[var])

    if len(missing_variables) != 0:
        variables = "\t- " + "\n\t- ".join(missing_variables)

        message = "❌ The following environment variables are required. "
        message += "Please set their values in the `.env` file:\n"
        message += variables

        raise RuntimeError(message)

    return environment


def get_mailbox(env: Environment) -> POP3_SSL:
    """
    Connect to the mailbox.

    Args:
        env: Environment object containing the mailbox server URL, port, email account and password.

    Returns:
        POP3_SSL: The mailbox object.

    Raises:
        SystemExit: On error connecting to the mailbox.
    """
    mailbox = POP3_SSL(env.POP3_SERVER, env.POP3_PORT)

    try:
        mailbox.user(env.EMAIL_ACCOUNT)
        mailbox.pass_(env.EMAIL_PASSWORD)

        return mailbox
    except error_proto as e:
        print(f"❌ Error connecting to the mailbox: {e}")
        exit(1)


def close_mailbox(mailbox: POP3_SSL) -> None:
    """
    Close the mailbox.

    Raises:
        SystemExit: On error closing the mailbox.
    """
    try:
        mailbox.quit()
    except error_proto as e:
        print(f"❌ Error closing the mailbox: {e}")
        exit(1)


def test_connection(mailbox: POP3_SSL) -> None:
    """
    Test connection to the mailbox and print the total number of emails.

    Args:
        mailbox: The mailbox object.
    """
    num_messages = len(mailbox.list()[1])
    print(f"📩 Total emails: {num_messages}")


def get_email_by_sender_or_subject(
    mailbox: POP3_SSL,
    sender: Optional[str] = None,
    subject: Optional[str] = None,
) -> None:
    """
    Retrieve and print the content of an email by sender or subject.

    Args:
        mailbox: The mailbox object.
        sender: The sender's email address to search for.
        subject: The subject of the email to search for.
    """
    if sender is None and subject is None:
        print("❌ Please provide either a sender or a subject to search for.")
        return

    _, messages, _ = mailbox.list()

    for msg in messages:
        msg_num = msg.decode().split()[0]
        _, raw_email, _ = mailbox.retr(msg_num)
        email_data = b"\n".join(raw_email).decode("utf-8")

        parsed_email = Parser(policy=default).parsestr(email_data)

        email_sender = ""
        if sender is not None:
            email_sender = parsed_email.get("From")  # type: ignore

        email_subject = ""
        if subject is not None:
            email_subject = parsed_email.get("Subject")  # type: ignore

        if sender in email_sender or subject in email_subject:  # type: ignore
            print(f"\n📩 Email Found: {email_subject} from {email_sender}\n")
            print(parsed_email.as_string())
            return

    print("❌ No email found matching the criteria.")


def main() -> None:
    """
    Main entry point.

    Loads the environment variables from the `.env` file and test the connection to the mailbox.
    """
    environment: Environment = load_environment()

    mailbox = get_mailbox(environment)
    test_connection(mailbox)
    close_mailbox(mailbox)


if __name__ == "__main__":
    main()
