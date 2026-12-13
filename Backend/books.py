from Backend.database import get_connection, close_connection

def get_all_books():
    """Retrive the bookstore catalog."""
    connection = get_connection()

    if not connection:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                b.Title
                , p.Name
                , b.Author
                , b.BookID
                , b.Price
            FROM Books as b
            left join Publisher as p on p.PublisherID = b.PublisherID
            order by b.Title
        """

        cursor.execute(query)
        return cursor.fetchall()

    except Exception as e:
            print(f"Unable to retrieve books: {e}")
            return []

    finally:
        if cursor:
            cursor.close()
        close_connection(connection)

def search_books(query):
    """Search books by title or author."""
    connection = get_connection()

    if not connection:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        sql = """
            SELECT
                b.Title
                , p.Name
                , b.Author
                , b.BookID
                , b.Price
            FROM Books as b
            left join Publisher as p on p.PublisherID = b.PublisherID
            where b.Title like %s
                OR b.Author like %s
            order by b.Title
        """

        search_term = f"%{query}%"

        cursor.execute(sql, (search_term, search_term))
        return cursor.fetchall()

    except Exception as e:
        print(f"Book search failed: {e}")
        return []
    
    finally:
        if cursor:
            cursor.close()
        close_connection(connection)

def get_book_by_id(book_id):
    """Retrieve one book using its database ID."""
    connection = get_connection()

    if not connection:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                b.Title
                , p.Name
                , b.Author
                , b.BookID
                , b.Price
            FROM Books as b
            LEFT JOIN Publisher as p
                ON b.PublisherID = p.PublisherID
            WHERE b.BookID = %s
        """

        cursor.execute(query, (book_id,))
        return cursor.fetchone()

    except Exception as e:
        print(f"Unable to retrieve book: {e}")
        return None

    finally:
        if cursor:
            cursor.close()
        close_connection(connection)

if __name__ == "__main__":
    books = get_all_books()

    for book in books:
        print(book)