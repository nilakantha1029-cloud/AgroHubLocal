"""
view_db.py — AgroHub Database Viewer
Run: python view_db.py
Shows all users, admin accounts, and database summary
"""
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'agrohub.db')

def line(char='─', n=80):
    print(char * n)

def view_db():
    if not os.path.exists(DB_PATH):
        print("❌ agrohub.db not found. Run the app first so the database gets created.")
        return

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    print()
    line('═')
    print("  🌾  AgroHub — Database Viewer")
    line('═')

    # ── USERS ─────────────────────────────────────────────────
    users = conn.execute("SELECT id, role, first_name, last_name, email, phone, created_at FROM users ORDER BY id").fetchall()
    print(f"\n📋 USERS TABLE  ({len(users)} records)")
    line()
    if users:
        print(f"  {'ID':<5} {'ROLE':<18} {'NAME':<25} {'EMAIL':<35} {'PHONE':<15} {'JOINED'}")
        line()
        for u in users:
            name = f"{u['first_name']} {u['last_name']}"
            joined = str(u['created_at'])[:10] if u['created_at'] else '-'
            phone  = u['phone'] or '-'
            print(f"  {u['id']:<5} {u['role']:<18} {name:<25} {u['email']:<35} {phone:<15} {joined}")
    else:
        print("  (no users yet — sign up on the app first)")

    # ── ADMIN USERS ───────────────────────────────────────────
    admins = conn.execute("SELECT id, name, email, created_at FROM admin_users ORDER BY id").fetchall()
    print(f"\n🔐 ADMIN_USERS TABLE  ({len(admins)} records)")
    line()
    if admins:
        print(f"  {'ID':<5} {'NAME':<25} {'EMAIL':<35} {'CREATED'}")
        line()
        for a in admins:
            created = str(a['created_at'])[:10] if a['created_at'] else '-'
            print(f"  {a['id']:<5} {a['name']:<25} {a['email']:<35} {created}")
    else:
        print("  (no admin accounts yet)")
        print()
        print("  ⚠️  To create an admin account, run:")
        print("       python create_admin.py")

    # ── SUMMARY ───────────────────────────────────────────────
    print(f"\n📊 DATABASE SUMMARY")
    line()
    tables = [
        ('users',            'Total registered users'),
        ('admin_users',      'Admin accounts'),
        ('listings',         'Product listings'),
        ('orders',           'Orders placed'),
        ('cart_items',       'Items in carts'),
        ('service_listings', 'Service listings'),
        ('service_bookings', 'Service bookings'),
        ('support_tickets',  'Support tickets'),
        ('notifications',    'Notifications'),
        ('faq',              'FAQ entries'),
        ('contact_messages', 'Contact form messages'),
    ]
    for table, label in tables:
        try:
            count = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            bar = '█' * min(count, 30)
            print(f"  {label:<30} {count:>5}  {bar}")
        except:
            pass

    # ── ROLE BREAKDOWN ────────────────────────────────────────
    if users:
        print(f"\n👥 USERS BY ROLE")
        line()
        roles = conn.execute("SELECT role, COUNT(*) as cnt FROM users GROUP BY role ORDER BY cnt DESC").fetchall()
        for r in roles:
            bar = '█' * r['cnt']
            print(f"  {r['role']:<20} {r['cnt']:>4}  {bar}")

    print()
    line('═')
    print(f"  Database file: {DB_PATH}")
    line('═')
    print()
    conn.close()

if __name__ == '__main__':
    view_db()
