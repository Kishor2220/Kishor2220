import sqlite3
import unittest
from demo import QUERY
from sync import nearest


class Examples(unittest.TestCase):
    def test_item_level_return(self):
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        db.executescript("""
          CREATE TABLE order_items(order_id,item_id,status,pickup,inspection,repair);
          CREATE TABLE return_cases(order_id,item_id,PRIMARY KEY(order_id,item_id));
          INSERT INTO order_items VALUES (1,1,'delivered',1,1,1),
          (1,2,'delivered',15,5,10),(2,1,'in transit',0,0,0);
          INSERT INTO return_cases VALUES(1,1);
        """)
        self.assertEqual(db.execute(QUERY).fetchone(), (1,2,15,5,10,30))
        db.execute("INSERT INTO return_cases VALUES(1,2)")
        self.assertIsNone(db.execute(QUERY).fetchone())
        with self.assertRaises(sqlite3.IntegrityError):
            db.execute("INSERT INTO return_cases VALUES(1,2)")

    def test_nearest_and_tie(self):
        self.assertEqual(nearest([981,1015],1010),1015)
        self.assertEqual(nearest([980,1020],1000),980)

    def test_missing_and_boundary(self):
        self.assertIsNone(nearest([],1000))
        self.assertIsNone(nearest([949],1000))
        self.assertEqual(nearest([950],1000),950)
