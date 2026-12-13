# Backend-Revised fixes

These changes were tested against [`Backend-Workingdev` at `e8c9de2`](https://github.com/iweber63/cy310-bookstore/commit/e8c9de243f749be669f0f15391e44448ea3aaf4a) before being applied to `Backend-Revised`.

## Changes

| File | Change |
| --- | --- |
| `Backend/transactions.py` | After each insert, read back the new row inside the same MySQL transaction. Roll back if the amount or timestamp is missing. When the caller supplies the prices the customer confirmed, compare them with the amounts set by MySQL before commit. A difference rolls back the whole purchase and returns the current amounts to checkout through `CheckoutPriceChanged`. Existing two-argument callers still receive a success or failure result. |
| `Frontend/checkout.py` | Pass the displayed per-book prices to the transaction function. If any changed, refresh the prices and total in the current cart and require a new confirmation. A failed purchase keeps the cart. |
| `Backend/authentication.py` | Add an optional database-error exception for callers that need to distinguish unavailable authentication from invalid credentials. |
| `Frontend/login.py` | Clear the masked password entry as soon as the form is submitted. Show a separate unavailable message for a database connection or query failure. Wrong passwords and unknown accounts still share one rejection message. |
| `DatabaseFiles/InsertStatements.txt` | Remove the malformed comment and the other plaintext demo-password comments. Replace the four exposed demo hashes with disabled placeholders while retaining the seed accounts and their relationships. |
| `DatabaseFiles/StoredProcedures.txt` | Make the `AddAccount` password parameter wide enough for bcrypt hashes, require a bcrypt-shaped value, and include a `DROP PROCEDURE IF EXISTS` for replacing this routine. |
| `DatabaseFiles/MigratePasswordColumn.txt` | Add an explicit migration to widen `Account.Password` on databases that already have the old column. The migration leaves existing password values as-is. |
| `.env.example`, `.gitignore`, and `NeededMySQLCommands for application connection.txt` | Omit the tracked `.env` from this copy, provide a blank-password template, and rename `gitignore` to `.gitignore` so it applies. The MySQL setup script creates the loopback app account with a generated password and the same table privileges as before. |
| `VisualStudioPythonTerminalCommands.txt` | Document `bcrypt` alongside `mysql-connector-python` and `python-dotenv`. |
| `Launch Bookstore.pyw` | Start `main.py` from the app folder without a console window and show a dialog if startup fails. Use the project’s `.venv` when present and otherwise use an installed Python. |

## Start with a fresh local database

1. Create a local MySQL database named `cy310`. As the database administrator, apply `CreateStatements.txt`, `InsertStatements.txt`, `StoredProcedures.txt`, and `Triggers.txt` in that order. Install the triggers before running the app.
2. Run the SQL in `NeededMySQLCommands for application connection.txt` once as the database administrator. Copy `.env.example` to `.env` and put only the generated **local MySQL app account password** in `DB_PASSWORD`. Adjust the port and database name if needed. If you use a different database name, use it in the grant statements too. MySQL returns the generated password when it creates the account. [MySQL `CREATE USER` reference](https://dev.mysql.com/doc/refman/8.4/en/create-user.html)
3. Install the Python dependencies with `python -m pip install mysql-connector-python python-dotenv bcrypt`. Use a virtual environment if the machine already has Python packages for other projects.
4. Provision a local test login. The seed records start disabled. Generate a bcrypt hash with the following command and use the hash to set a seeded account’s `Password` as the database administrator. Choose a separate password for each account you enable.

   ```powershell
   python -c "from getpass import getpass; from Backend.authentication import hash_password; print(hash_password(getpass('Local demo password: ')))"
   ```

   ```sql
   UPDATE Account
   SET Password = '<generated bcrypt hash>'
   WHERE Username = '<seed username>' AND Password = '!disabled';
   ```

5. Double-click `Launch Bookstore.pyw` or run `python main.py`. The launcher was smoke-tested on 64-bit Windows with Python 3.12. Signing in and checking out use the local MySQL setup above.

## Upgrade an existing local database

Apply `DatabaseFiles/MigratePasswordColumn.txt`. To replace an existing `AddAccount`, run only the block in `StoredProcedures.txt` that begins with `DROP PROCEDURE IF EXISTS AddAccount//`, with `DELIMITER //` before the block and the file’s final `DELIMITER ;` after it. Existing plaintext passwords and the previously published demo credentials require a reset to new bcrypt hashes in databases that already contain those accounts. Existing databases and Git history retain credentials previously stored there.

## Local verification

**49 of 49 checks passed** on Windows with Python 3.12, Tkinter, and a separate MySQL 8.4.13 instance bound to loopback. The tests ran the app’s normal `main()` and invoked real Tkinter widget callbacks with scripted dialog responses. The test used disposable schemas, generated credentials, and direct MySQL queries to verify what persisted. The MySQL test server was shut down afterward.

- Fresh setup imported the four SQL files without edits and loaded the app with the three documented dependencies. The four prior demo credentials were rejected. All four seed accounts worked after provisioning them with freshly generated passwords.
- Login rejected blank input, a wrong password, and an unknown username. It cleared the password field after rejection and displayed a distinct error when MySQL was unreachable.
- A two-book purchase persisted the expected account, books, amounts, and timestamps and cleared the cart. Empty checkout and cancelling wrote no rows. A missing book rolled back the entire purchase and retained the cart.
- When the price changed from $4.00 to $9.25 after the first quote, the app rolled back the write and refreshed the total. Only the second confirmation saved a purchase at $9.25. Changing both line-item prices while keeping the same total also required a new confirmation.
- In a schema with no transaction triggers and the required app grants, the backend detected the missing amount and timestamp and rolled back the insert. The wishlist update also rolled back in the stale-price test with the normal triggers installed.
- `AddAccount` rejected plaintext and accepted a bcrypt hash that worked at login. The migration preserved existing data, widened the legacy column to 255 characters, and ran twice successfully. Replacing the old routine then enabled a new bcrypt login on the migrated schema.
