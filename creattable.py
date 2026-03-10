sql = '''
  create table book(
    id integer primary key,
    NameBook text not null,
    Author text not null,
    Year integer not null,
    Price integer not null,
    Copy integer not null
  );
'''

from db_connect import db, cursor
cursor.execute(sql)
db.commit()
