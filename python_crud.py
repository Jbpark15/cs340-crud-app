""" CS340 Python CRUD Assignment Template File
-- Name: <Joseph Park>
-- Citation for the following code: 
-- Code provided from cs340@OSU
-- (Explain degree of originality, e.g. "Code provided from CS340 @ OSU", and a summary of the prompts submitted to the AI tool. If original, just say "Original work, no AI tools were used.")


-- Your code goes below here
"""

from sqlite3 import Cursor

import mysql.connector


class CertPersonQueries(object):
    """Python app that queries people/cert relationships in bsg_db."""

    def __init__(self, cursor, connection=None):
        self.cursor = cursor
        self.connection = connection

    def _commit(self):
        """Commit if a connection object was provided."""
        if self.connection is not None:
            self.connection.commit()

    def get_all_people_cert(self, mode="byc"):
        """
        Join people fname, lname with certs through bsg_cert_people.
        If mode is by person (byp): output columns are (*fname, lname, cert).
        If mode is by cert (byc): output columns are (cert*, fname, lname).
        Default is byc. *Orderby.
        """
        # TODO: check mode (byp or byc)
        if mode == 'byp':
        # TODO: write and execute JOIN query for byp
            sql = """
            SELECT bsg_people.fname, bsg_people.lname, bsg_cert.title AS cert
            FROM bsg_people
            JOIN bsg_cert_people ON bsg_cert_people.pid = bsg_people.id
            JOIN bsg_cert ON bsg_cert.id = bsg_cert_people.cid
            ORDER BY bsg_people.fname
            """
            self.cursor.execute(sql)
            results = self.cursor.fetchall()
            return results
        # TODO: write and execute JOIN query for byc
        else:
            sql = """
            SELECT bsg_cert.title AS cert, bsg_people.fname, bsg_people.lname
            FROM bsg_people
            JOIN bsg_cert_people ON bsg_cert_people.pid = bsg_people.id
            JOIN bsg_cert ON bsg_cert.id = bsg_cert_people.cid
            ORDER BY cert
            """
            self.cursor.execute(sql)
            results = self.cursor.fetchall()
            return results
        # TODO: return results

        pass

    def cnt_cert_person(self, mode="byc"):
        """
        Count certifications grouped by person (byp) -output *fname, lname, count
        Or count people grouped by certificate (byc) -output *cert, count
        Default is byc. *Orderby.
        """
        # TODO: if mode == "byp", GROUP BY person
        if mode == 'byp': 
            sql = """
            SELECT bsg_people.fname, bsg_people.lname, COUNT(bsg_cert_people.cid) AS count 
            FROM bsg_people
            LEFT JOIN bsg_cert_people ON bsg_cert_people.pid = bsg_people.id
            LEFT JOIN bsg_cert ON bsg_cert.id = bsg_cert_people.cid
            GROUP BY bsg_people.id
            ORDER BY bsg_people.fname 
            """
            self.cursor.execute(sql)
            results = self.cursor.fetchall()
            return results
        # TODO: else, GROUP BY cert
        else:
            sql = """
            SELECT bsg_cert.title AS cert, COUNT(bsg_cert_people.pid) AS count 
            FROM bsg_cert
            LEFT JOIN bsg_cert_people ON bsg_cert_people.cid = bsg_cert.id
            LEFT JOIN bsg_people ON bsg_people.id = bsg_cert_people.pid
            GROUP BY bsg_cert.id
            ORDER BY cert
            """
            self.cursor.execute(sql)
            results = self.cursor.fetchall()
            return results
        # TODO: execute and return results
        pass
    
    def add_cert_person(self, c=None, p=None):
        """Insert cert-person pair into bsg_cert_people."""
        # TODO: INSERT INTO bsg_cert_people (cid, pid)
        sql = """
        INSERT INTO bsg_cert_people (cid, pid)
        VALUES (%s,%s) 
        """
        # TODO: handle mysql.connector.Error duplicate (errno 1062)
        # TODO: commit and return rowcount or duplicate error text
        try:
            self.cursor.execute(sql, (c, p))
            self._commit()
            rowcount = self.cursor.rowcount
            return rowcount
        except mysql.connector.Error as error:
            if error.errno == 1062:
                return "Error: Duplicate entry"
            else:
                return "Error"
        pass

    def update_cert(self, c=None, p=None):
        """
        Update the cert assignment for a given person.
        """
        # TODO: UPDATE bsg_cert_people SET cid=%s WHERE ...
        sql = """
        UPDATE bsg_cert_people
        SET cid=%s 
        WHERE pid=%s
        """
        # TODO: commit and return rowcount
        try:
            self.cursor.execute(sql, (c, p))
            self._commit()
            rowcount = self.cursor.rowcount
            return rowcount
        except mysql.connector.Error as error:
            if error.errno == 1062:
                return "Error: Duplicate entry"
            else:
                return "Error"
        pass

    def delete_cert(self, c=None, p=None):
        """Delete one cert-person relationship."""
        # TODO: DELETE FROM bsg_cert_people WHERE cid=%s AND pid=%s
        sql = """
        DELETE FROM bsg_cert_people 
        WHERE bsg_cert_people.cid=%s AND bsg_cert_people.pid=%s
        """
        # TODO: commit and return rowcount
        self.cursor.execute(sql, (c, p))
        self._commit()
        rowcount = self.cursor.rowcount
        return rowcount

        pass
