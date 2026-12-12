# Connecting the CY310 bookstore

This guide explains how to connect the course project’s Tkinter screens to its MySQL database. The first working version should take one customer from Browse through sign-in, wishlist or cart, simulated checkout, and receipt review, all in the same window.

Based on [course repository main at 1b3e3b1](https://github.com/iweber63/cy310-bookstore/tree/1b3e3b15defecdc014d7907b797c7cc760d62578). The [Game’s-Wonder branch](https://github.com/iweber63/cy310-bookstore/tree/e15eb65ea6776a073be3a1435b7a1ab1d0c96008) has separate Lantern Books ZIPs that demonstrate the finished flow. The instructions below use the course project’s tables, procedures, and screens.

## What to connect

| Existing file | What it provides | What to wire up |
| --- | --- | --- |
| `Frontend/login.py` | A Tkinter login screen | Mask the password, connect sign-in, and hand the authenticated account to the application controller. |
| `FrontendPt2/Browse.py` | Local search over placeholder titles | Replace the list with a query against `Books`. Keep each result’s `BookID` alongside its display fields. |
| `Frontend/cart.py` | A list and a remove action | Show the signed-in account’s cart using book IDs. |
| `Frontend/checkout.py` | A checkout layout | Show the backend quote and a simulated order button. Remove the card number, expiry, and security code inputs. |
| `DatabaseFiles/` | MySQL schema, starter data, procedures, and triggers | Build one development schema and call it through a small Python service. |

The main branch has the screens and SQL pieces but no wired application entry point in the reviewed snapshot. `app.py` and `bookstore_service.py` below are suggested names for the glue code. [Current source tree](https://github.com/iweber63/cy310-bookstore/tree/1b3e3b15defecdc014d7907b797c7cc760d62578)

## 1. Build the development database

Create a disposable MySQL schema such as `cy310_bookstore_dev` and select it in the MySQL client or Workbench. Run the scripts in the order specified by the team.

1. `DatabaseFiles/CreateStatements.txt`
2. `DatabaseFiles/InsertStatements.txt`
3. `DatabaseFiles/Triggers.txt`
4. `DatabaseFiles/StoredProcedures.txt`

Loading the seed rows first preserves their historical transaction dates and avoids removing seed wishlists as those historical transactions are loaded. Keep the `DELIMITER` commands when running the trigger and procedure scripts in a supporting MySQL client. Use a fresh schema for the initial build because the seed rows and routine definitions are not an idempotent setup script. [Team database build guide](https://github.com/iweber63/cy310-bookstore/blob/1b3e3b15defecdc014d7907b797c7cc760d62578/DatabaseFiles/DatabaseBuildGuide.txt) · [MySQL delimiter documentation](https://dev.mysql.com/doc/refman/8.4/en/stored-programs-defining.html)

Verify the selected schema contains `Profile`, `Account`, `Publisher`, `Books`, `Wishlist`, and `Txns`. Verify the tables involved in checkout use a transactional engine such as InnoDB and that the transaction triggers are attached. Browse can be brought up immediately with the seeded books. Connect live login after the password storage change in step 3.

## 2. Use one window and one service

Create `tk.Tk()` and call `mainloop()` once in the entry point. Turn each current screen into a `ttk.Frame` or a function that builds widgets inside a parent frame. The controller swaps the content frame for Browse, Sign in, Cart, Review order, and Receipts. Back or Escape returns to the preceding page and can preserve the search. Replace `from cart import cart` in checkout with a view of the cart owned by the application session. Importing a screen should only define its widgets and functions.

Each button follows the same pattern.

> **Tkinter button → Python service → MySQL → update the current screen**

The service accepts book IDs, consults the verified session for the account ID and access, and returns plain data for the UI. It never needs access to a Tkinter widget. Use a worker for password hashing or potentially slow database work, and send results back to Tkinter with `root.after(...)`. Disable the submit button while that operation is in progress.

### First connection and catalog query

If the team uses MySQL Connector/Python, set `BOOKSTORE_DB_NAME`, `BOOKSTORE_DB_USER`, and `BOOKSTORE_DB_PASSWORD` in the process environment. Use a dedicated local application account with only the table and routine permissions it needs. Keep database provisioning under a separate setup account. The following example searches the fields already present in the team’s schema and keeps `BookID` as the selection key.

```python
import os
from contextlib import closing

import mysql.connector


def connect_bookstore():
    return mysql.connector.connect(
        host="127.0.0.1",
        database=os.environ["BOOKSTORE_DB_NAME"],
        user=os.environ["BOOKSTORE_DB_USER"],
        password=os.environ["BOOKSTORE_DB_PASSWORD"],
        connection_timeout=5,
    )


def search_books(search_text):
    term = search_text.strip()
    if len(term) > 100:
        raise ValueError("Search accepts up to 100 characters.")
    with closing(connect_bookstore()) as db, closing(db.cursor(dictionary=True)) as cur:
        cur.execute(
            """
            SELECT BookID, Title, Author, Price
            FROM Books
            WHERE %s = '' OR LOCATE(%s, Title) > 0 OR LOCATE(%s, Author) > 0
            ORDER BY Title, BookID
            LIMIT 100
            """,
            (term, term, term),
        )
        return cur.fetchall()
```

Refresh the list using the returned rows. A search term is passed as data through the connector’s placeholders. Keep SQL statements in the service so they remain reviewable. Test Browse first with an empty search and an ordinary title containing an apostrophe. [Course schema](https://github.com/iweber63/cy310-bookstore/blob/1b3e3b15defecdc014d7907b797c7cc760d62578/DatabaseFiles/CreateStatements.txt#L47-L61) · [Connector/Python parameter binding](https://dev.mysql.com/doc/connector-python/en/connector-python-api-mysqlcursor-execute.html)

## 3. Make sign-in establish the account

The current `Account.Password` and `AddAccount` input both hold 20 characters, and `AddAccount` stores the value it receives. Change both together before connecting login. Keep the column and procedure names if that helps the team’s integration, widen the password storage and the routine parameter to hold a full encoded hash, and pass a hash from Python. For an existing schema, write a migration for the column and recreate the routine. Editing the setup script alone affects only a fresh schema.

Use an established password hashing implementation such as Argon2id, or reuse the personal prototype’s salted scrypt implementation if the project is keeping its Python dependencies small. Hash passwords before writing. Replace the disposable seed credentials with newly generated hashes or reset the accounts while preserving the IDs used by seed wishlists and receipts. Use a signup path that keeps the existing `USER` default.

1. Read the account by username using a bound parameter. Verify the entered password against the stored hash in the service.
2. On success, keep the account ID and its effective permissions in the service’s session state. For a desktop-only prototype that can be an in-process session. Derive ownership from that session on each protected command.
3. Use the same visible login error for unknown usernames and incorrect passwords. Limit repeated attempts, clear the password widget after submitting, and keep passwords and hashes out of application logs and UI records.
4. On logout, clear the session, cart and private screen state and return to Browse. A hidden button is a convenience. The corresponding service function must check permission when called.

Confirm the role policy before enabling staff screens. The seed maps `ADMIN → VIEWTXN`, `MANAG → FULL`, and `USER → NONE`. Decide what those labels mean for each staff action. Customer “own wishlist” and “own receipts” are separate from staff access to other accounts. [Role seed](https://github.com/iweber63/cy310-bookstore/blob/1b3e3b15defecdc014d7907b797c7cc760d62578/DatabaseFiles/InsertStatements.txt#L1-L9) · [Account procedure](https://github.com/iweber63/cy310-bookstore/blob/1b3e3b15defecdc014d7907b797c7cc760d62578/DatabaseFiles/StoredProcedures.txt#L39-L54) · [OWASP password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)

## 4. Connect wishlist and cart

Keep these as two separate actions. The current schema has a persistent `Wishlist` and no `Cart` table. For the first demo, hold cart book IDs in memory for the signed-in session, with one copy of a book per cart. Persist the wishlist using `AccountID` plus `BookID`. When listing or removing wishlist records, scope the query by the session account.

The wishlist trigger blocks saving a book the account has already bought. To prevent a repeated save from creating another identical row, add a unique constraint on `(AccountID, BookID)` and require both columns to be non-null after checking existing seed data. Treat an already-saved book as a normal outcome. In the cart, look up the current books and prices each time the user reviews an order. Use decimal values for money. [Wishlist and transaction tables](https://github.com/iweber63/cy310-bookstore/blob/1b3e3b15defecdc014d7907b797c7cc760d62578/DatabaseFiles/CreateStatements.txt#L63-L91) · [Wishlist trigger](https://github.com/iweber63/cy310-bookstore/blob/1b3e3b15defecdc014d7907b797c7cc760d62578/DatabaseFiles/Triggers.txt#L69-L76)

## 5. Complete checkout and show a receipt

On **Review order**, show the selected titles and quoted prices on the current screen. On **Place order**, use a fresh database connection and one transaction for the whole cart. Read and lock each selected catalog row in ascending book ID order, check it still exists and matches the reviewed price, and insert the transaction rows with only the session account ID and the book IDs. The current trigger sets amount and date from the database. The after-insert trigger removes only the buyer’s matching wishlist row.

Here is the service-side flow for the current schema. `account_id` comes from a session that the service has already verified. `quoted_books` is a nonempty dictionary mapping cart book IDs to the decimal prices from the reviewed quote.

```python
def place_simulated_order(account_id, quoted_books):
    if not quoted_books:
        raise ValueError("Your cart is empty.")
    receipt_ids = []
    with closing(connect_bookstore()) as db:
        db.start_transaction()
        try:
            with closing(db.cursor()) as cur:
                for book_id, quoted_price in sorted(quoted_books.items()):
                    cur.execute("SELECT Price FROM Books WHERE BookID = %s FOR UPDATE", (book_id,))
                    row = cur.fetchone()
                    if row is None or row[0] is None or row[0] != quoted_price:
                        raise ValueError("A book or price changed. Review your cart again.")
                    cur.execute(
                        "INSERT INTO Txns (AccountID, BookID) VALUES (%s, %s)",
                        (account_id, book_id),
                    )
                    receipt_ids.append(cur.lastrowid)
            db.commit()
        except Exception:
            db.rollback()
            raise
    return receipt_ids
```

Clear the cart and show the saved receipt IDs after a successful commit. On a failure before commit, keep the cart and allow the user to review it again. If a connection drops during commit and the outcome is unclear, check transaction history before retrying. Query receipts by the session account ID unless an approved staff permission allows viewing other customers. The current table records one `TxnID` per book, so a cart with three books produces three transaction rows. A shared order number, quantities, inventory, and real-payment handling are outside this basic checkout. [Course transaction triggers](https://github.com/iweber63/cy310-bookstore/blob/1b3e3b15defecdc014d7907b797c7cc760d62578/DatabaseFiles/Triggers.txt#L34-L67) · [MySQL locking reads](https://dev.mysql.com/doc/refman/8.4/en/innodb-locking-reads.html) · [Connector/Python commit](https://dev.mysql.com/doc/connector-python/en/connector-python-api-mysqlconnection-commit.html)

## Add staff actions after the customer flow works

Use the existing `AddBook` and `AddPublisher` procedures for inserts. Pass validated arguments and read their returned IDs. Keep the staff permission check in the service. The triggers already provide some price and email checks, but the UI should give clear errors and leave the last saved data on screen until a change succeeds. [Course stored procedures](https://github.com/iweber63/cy310-bookstore/blob/1b3e3b15defecdc014d7907b797c7cc760d62578/DatabaseFiles/StoredProcedures.txt) · [Connector/Python callproc](https://dev.mysql.com/doc/connector-python/en/connector-python-api-mysqlcursor-callproc.html)

## First demo checklist

- [ ] Open the application and browse books directly from MySQL.
- [ ] Sign in with a disposable customer account. Check that an incorrect password produces the expected generic error.
- [ ] Add a book to the wishlist, add it to the cart, review the price, and place a simulated order.
- [ ] Verify the database saved the current catalog price and its own timestamp, removed the buyer’s wishlist entry, and kept another customer’s wishlist intact.
- [ ] Check that a changed price returns to order review and that a failed cart operation leaves no partial receipts.
- [ ] Verify customers only see their own receipts and that an unapproved account cannot use staff actions.
- [ ] Sign out and confirm the next account starts without the previous account’s cart or private views.
- [ ] Navigate the whole flow inside one window.

The SQL and Python examples are starting points for the integration. Run the checklist against the team’s disposable MySQL build before calling the connected app complete.
