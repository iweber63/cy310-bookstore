
from Backend.database import get_connection, close_connection


class CheckoutPriceChanged(Exception):
    def __init__(self, prices):
        super().__init__("One or more book prices changed")
        self.prices = prices


def create_transactions(account_id, book_ids, *, expected_prices=None):

    if not isinstance(account_id, int) or account_id <= 0:
        return False

    book_ids = tuple(book_ids or ())
    if not book_ids:
        return False

    if expected_prices is not None:
        expected_prices = tuple(expected_prices)
        if len(expected_prices) != len(book_ids):
            return False

    if any(not isinstance(book_id, int) or book_id <= 0
           for book_id in book_ids):
        return False

    connection = get_connection()

    if not connection:
        return False

    cursor = None

    try:
        connection.start_transaction()
        cursor = connection.cursor()

        query = """
            INSERT INTO Txns (AccountID, BookID)
            VALUES (%s, %s)
        """

        recorded_prices = []
        for book_id in book_ids:
            cursor.execute(query, (account_id, book_id))
            transaction_id = cursor.lastrowid
            cursor.execute(
                "SELECT TxnAmount, TxnDateTime FROM Txns WHERE TxnID = %s",
                (transaction_id,)
            )
            transaction = cursor.fetchone()
            if transaction is None or any(value is None for value in transaction):
                raise ValueError("Transaction amount or timestamp is missing. Check the transaction triggers.")
            recorded_prices.append(transaction[0])

        if expected_prices is not None and tuple(recorded_prices) != expected_prices:
            raise CheckoutPriceChanged(recorded_prices)

        connection.commit()
        return True

    except CheckoutPriceChanged:
        connection.rollback()
        raise
    except Exception as e:
        connection.rollback()
        print(f"Purchase failed: {e}")
        return False

    finally:
        if cursor:
            cursor.close()
        close_connection(connection)


def get_user_transactions(account_id):
    connection = get_connection()

    if not connection:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                Txns.TxnID,
                Books.Title,
                Txns.TxnAmount,
                Txns.TxnDateTime
            FROM Txns
            JOIN Books ON Txns.BookID = Books.BookID
            WHERE Txns.AccountID = %s
            ORDER BY Txns.TxnDateTime DESC
        """

        cursor.execute(query, (account_id,))
        return cursor.fetchall()

    except Exception as e:
        print(f"Transaction retrieval failed: {e}")
        return []

    finally:
        if cursor:
            cursor.close()
        close_connection(connection)


def get_all_transactions():
    connection = get_connection()

    if not connection:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                TxnID,
                AccountID,
                BookID,
                TxnAmount,
                TxnDateTime
            FROM Txns
            ORDER BY TxnDateTime DESC
        """

        cursor.execute(query)
        return cursor.fetchall()

    except Exception as e:
        print(f"Transaction retrieval failed: {e}")
        return []

    finally:
        if cursor:
            cursor.close()
        close_connection(connection)
