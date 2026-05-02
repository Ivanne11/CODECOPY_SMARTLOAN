"""reset_admin.py

Utility script to reset the admin user's password to a known value.

Usage:
    python reset_admin.py            # resets 'admin' password to 'Admin1234'
    python reset_admin.py --user bob --password Secret123

This script uses the project's DB config and hashing utilities so it should be
run from the project root (where config.py and models.py are importable).
"""
import argparse
import sys

from models import get_db_connection
from models import hash_password


def reset_admin(username: str, password: str):
    try:
        conn = get_db_connection()
    except Exception as e:
        print(f"Error: could not connect to database: {e}")
        return 2

    cursor = conn.cursor()
    new_hash = hash_password(password)

    try:
        # Try to update existing user
        cursor.execute("UPDATE users SET password_hash = %s, updated_at = NOW() WHERE username = %s",
                       (new_hash, username))
        if cursor.rowcount == 0:
            # No such user — create default admin
            print(f"User '{username}' not found. Creating new user with role 'admin'.")
            cursor.execute(
                """
                INSERT INTO users (username, password_hash, full_name, email, role, status)
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (username, new_hash, 'System Administrator', f'{username}@smartloan.local', 'admin', 'active')
            )
        conn.commit()
        print(f"Password for user '{username}' has been set/reset successfully.")
        return 0
    except Exception as e:
        try:
            conn.rollback()
        except Exception:
            pass
        print(f"Database error while resetting password: {e}")
        return 3
    finally:
        try:
            cursor.close()
        except Exception:
            pass
        try:
            conn.close()
        except Exception:
            pass


def main(argv=None):
    parser = argparse.ArgumentParser(description='Reset or create admin user password')
    parser.add_argument('--user', '-u', default='admin', help='Username to reset (default: admin)')
    parser.add_argument('--password', '-p', default='Admin1234', help='New password to set (default: Admin1234)')
    args = parser.parse_args(argv)

    code = reset_admin(args.user, args.password)
    sys.exit(code)


if __name__ == '__main__':
    main()
