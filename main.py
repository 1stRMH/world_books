import sys
from PyQt6 import uic
from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from db_connect import db, cursor

class MainWindow(QMainWindow):
  def __init__(self):
    super().__init__()
    uic.loadUi('bookgui.ui', self)
    self.id = 0

    self.WorldBooks.setColumnWidth(0, 50)
    self.WorldBooks.setColumnWidth(1, 150)
    self.WorldBooks.setColumnWidth(2, 150)
    self.WorldBooks.setColumnWidth(3, 100)
    self.WorldBooks.setColumnWidth(4, 180)

    self.show_all_books()
    self.btn_add.clicked.connect(self.insert_Books)
    self.WorldBooks.cellClicked.connect(self.selected_row)
    self.btn_update.clicked.connect(self.update_book)
    self.btn_delete.clicked.connect(self.delete_book)
    self.btn_clear.clicked.connect(self.clear)
    self.btn_search.clicked.connect(self.search_book)

  def insert_Books(self):
    NameBook = self.txt_namebook.text()
    Author = self.txt_author.text()
    Year = (self.txt_year.text())
    Price = (self.txt_price.text())
    Copy = (self.txt_Copy.text())


    sql = 'insert into book(NameBook, Author, Year, Price, Copy) values(?, ?, ?, ?, ?)'
    values = (NameBook, Author, Year, Price, Copy)

    rs = cursor.execute(sql, values)
    db.commit()
    if rs.rowcount>0:
      QMessageBox.information(self, 
                              'Information', 
                              'Insert Books successful!')
      self.show_all_books()
    else:
      QMessageBox.warning(self, 
                              'Warning', 
                              'Unable to insert Books!')

    self.clear()

  def show_books(self, books):
      n = len(books)
      self.WorldBooks.setRowCount(n)
      row = 0
      for book in books: 
        self.WorldBooks.setItem(row, 0, QTableWidgetItem(str(book[0])))
        self.WorldBooks.setItem(row, 1, QTableWidgetItem(book[1]))
        self.WorldBooks.setItem(row, 2, QTableWidgetItem(book[2]))
        self.WorldBooks.setItem(row, 3, QTableWidgetItem(str(book[3])))
        self.WorldBooks.setItem(row, 4, QTableWidgetItem(str(book[4])))
        self.WorldBooks.setItem(row, 5, QTableWidgetItem(str(book[5])))

        row += 1

  def show_all_books(self):
        sql = 'select * from book'
        books = cursor.execute(sql).fetchall()

        self.show_books(books)

  def selected_row(self):
    row = self.WorldBooks.currentRow()
    self.id = self.WorldBooks.item(row, 0).text()
    self.txt_namebook.setText(self.WorldBooks.item(row, 1).text())
    self.txt_author.setText(self.WorldBooks.item(row, 2).text())
    self.txt_year.setText(self.WorldBooks.item(row, 3).text())
    self.txt_price.setText(self.WorldBooks.item(row, 4).text())
    self.txt_Copy.setText(self.WorldBooks.item(row, 5).text())

    self.btn_update.setEnabled(True)
    self.btn_delete.setEnabled(True)
    self.btn_add.setEnabled(False)

    self.txt_namebook.setEnabled(False)
    self.txt_author.setEnabled(False)
    self.txt_year.setEnabled(False)

  def update_book(self):
    price = int(self.txt_price.text())
    copy = int(self.txt_Copy.text())
    sql = 'update book set Price = ?,Copy = ? where id = ?'
    values = (price,copy, self.id)

    row = cursor.execute(sql, values)
    db.commit()

    if row.rowcount>0:
      QMessageBox.information(self, 
                              'Information', 
                              'Update book successful!')
      self.show_all_books()
    else:
      QMessageBox.warning(self, 
                              'Warning', 
                              'Unable to update book!')
    self.clear()

  def delete_book(self):
    sql = 'delete from book where id = ?'
    values = (self.id, )

    row = cursor.execute(sql, values)
    db.commit()

    if row.rowcount>0:
      QMessageBox.information(self, 
                              'Information', 
                              'Delete book successful!')
      self.show_all_books()
    else:
      QMessageBox.warning(self, 
                              'Warning', 
                              'Unable to delete book!')
    self.clear()

  def clear(self):
    self.txt_namebook.setText('')
    self.txt_author.setText('')
    self.txt_year.setText('')
    self.txt_price.setText('')
    self.txt_Copy.setText('')

    self.txt_namebook.setEnabled(True)
    self.txt_author.setEnabled(True)
    self.txt_year.setEnabled(True)

    self.WorldBooks.clearSelection()

    self.btn_add.setEnabled(True)
    self.btn_update.setEnabled(False)
    self.btn_delete.setEnabled(False)

    self.show_all_books()

  def search_book(self):
    name = self.txt_search.text()
    sql = 'select * from book where NameBook like ?'
    values = (f'%{name}%', )

    books = cursor.execute(sql, values).fetchall()
    self.show_books(books)

    self.txt_search.setText('')

  def show_all_books(self):
    sql = 'select * from book'
    books = cursor.execute(sql).fetchall()

    self.show_books(books)


if __name__ == '__main__':
  app = QApplication(sys.argv)
  window = MainWindow()
  window.show()
  app.exec()

