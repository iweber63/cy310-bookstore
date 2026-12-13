
from Backend.database import get_connection, close_connection


def get_wishlist(account_id):
    connection = get_connection()

    if not connection:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                Books.Title,
                Publisher.Name,
                Books.Author,
                Books.BookID,
                Books.Price
            FROM Wishlist
            JOIN Books ON Wishlist.BookID = Books.BookID
            LEFT JOIN Publisher
                ON Books.PublisherID = Publisher.PublisherID
            WHERE Wishlist.AccountID = %s
        """

        cursor.execute(query, (account_id,))
        return cursor.fetchall()

    except Exception as e:
        print(f"Wishlist retrieval failed: {e}")
        return []

    finally:
        if cursor:
            cursor.close()
        close_connection(connection)


def add_to_wishlist(account_id, book_id):
    connection = get_connection()

    if not connection:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO Wishlist (AccountID, BookID)
            VALUES (%s, %s)
        """

        cursor.execute(query, (account_id, book_id))
        connection.commit()

        return True

    except Exception as e:
        connection.rollback()
        print(f"Unable to add wishlist entry: {e}")
        return False

    finally:
        if cursor:
            cursor.close()
        close_connection(connection)


def remove_from_wishlist(account_id, book_id):
    connection = get_connection()

    if not connection:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            DELETE FROM Wishlist
            WHERE AccountID = %s AND BookID = %s
        """

        cursor.execute(query, (account_id, book_id))
        connection.commit()

        return cursor.rowcount > 0

    except Exception as e:
        connection.rollback()
        print(f"Unable to remove wishlist entry: {e}")
        return False

    finally:
        if cursor:
            cursor.close()
        close_connection(connection)
