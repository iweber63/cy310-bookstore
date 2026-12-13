
import bcrypt
from mysql.connector import Error

from Backend.database import get_connection, close_connection


class AuthenticationUnavailable(Exception):
    """The account database could not complete the login check."""


def hash_password(password):
    """Generate a bcrypt password hash."""
    return bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")


def verify_password(password, password_hash):
    """Verify a password against its bcrypt hash."""
    try:
        return bcrypt.checkpw(
            password.encode("utf-8"),
            password_hash.encode("utf-8")
        )
    except (ValueError, TypeError):
        return False


def authenticate_user(username, password, *, report_database_errors=False):
    """
    Authenticate a user.
    Returns account information on success, otherwise None.
    With report_database_errors, a database failure raises AuthenticationUnavailable.
    """
    connection = get_connection()

    if not connection:
        if report_database_errors:
            raise AuthenticationUnavailable
        return None

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT AccountID, Username, Password, ProfileID
            FROM Account
            WHERE Username = %s
        """

        cursor.execute(query, (username,))
        account = cursor.fetchone()

        if not account:
            return None

        if not verify_password(password, account["Password"]):
            return None

        return {
            "account_id": account["AccountID"],
            "username": account["Username"],
            "profile": account["ProfileID"]
        }

    except Error as e:
        print(f"Authentication error: {e}")
        if report_database_errors:
            raise AuthenticationUnavailable from e
        return None

    finally:
        if cursor:
            cursor.close()
        close_connection(connection)
