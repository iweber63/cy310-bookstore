
import bcrypt

from Backend.database import get_connection, close_connection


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


def authenticate_user(username, password):
    """
    Authenticate a user.
    Returns account information on success, otherwise None.
    """
    connection = get_connection()

    if not connection:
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

    except Exception as e:
        print(f"Authentication error: {e}")
        return None

    finally:
        if cursor:
            cursor.close()
        close_connection(connection)
