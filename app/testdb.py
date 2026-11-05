import sqlite3
import hashlib

# Open your .db file
conn = sqlite3.connect('trump.db')
cur = conn.cursor()

# Read all rows
cur.execute("SELECT rowid, cardno, cvv FROM carddetail")
rows = cur.fetchall()

for row in rows:
    rowid, cardno, cvv = row
    # Hash cardno and cvv
    hashed_cardno = hashlib.sha256(cardno.encode()).hexdigest()
    hashed_cvv = hashlib.sha256(cvv.encode()).hexdigest()
    
    # Update the row
    cur.execute("UPDATE carddetail SET cardno=?, cvv=? WHERE rowid=?",
                (hashed_cardno, hashed_cvv, rowid))

conn.commit()
conn.close()
