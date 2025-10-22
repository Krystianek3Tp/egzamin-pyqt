import sys

from PyQt6.QtWidgets import QMainWindow, QApplication, QFileDialog

from layout import Ui_Dialog


class MyForm(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.ui.zaszyfrujButton.clicked.connect(self.szyfruj)
        self.ui.zapiszSzyfrButton.clicked.connect(self.zapisz)
        self.show()

    def szyfruj(self):
            alfabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l",
                       "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]

            tekst_do_zaszyfrowania = self.ui.tekstEdit.toPlainText()
            if self.ui.kluczEdit.text() != "":
                klucz = int(self.ui.kluczEdit.text())
            else:
                klucz = 0

            zaszyfrowany_tekst = ""

            for znak in tekst_do_zaszyfrowania:
                if znak in alfabet:
                    index = alfabet.index(znak)
                    nowy_index = (index + klucz) % len(alfabet)
                    zaszyfrowany_tekst += alfabet[nowy_index]
                else:
                    zaszyfrowany_tekst += znak
            self.ui.zaszyfrowanyLabel.setText(zaszyfrowany_tekst)

    def zapisz(self):
        sciezka, _ = QFileDialog.getSaveFileName(self, 'Zapisz plik', '.')
        if not sciezka.endswith('.txt'):
            sciezka += '.txt'
        with open(sciezka, 'w') as plik:
            plik.write(self.ui.zaszyfrowanyLabel.text())

if __name__ == "__main__":
    app = QApplication(sys.argv)
    form = MyForm()
    app.exec()
