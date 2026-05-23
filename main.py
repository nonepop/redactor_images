from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QHBoxLayout,  QRadioButton, QGroupBox,QButtonGroup, QListWidget, QFileDialog
import os
from PIL import Image, ImageOps 
from PyQt5.QtGui import QPixmap
from PIL.ImageFilter import SHARPEN
app = QApplication([])
main_win = QWidget()
main_win.resize(800, 500)
main_win.setWindowTitle('Easy Editor')


papka = QPushButton('Папка')
spisok = QListWidget()
kartinka = QLabel('Картинка')
levo = QPushButton('Лево')
pravo = QPushButton('Право')
zerkalo = QPushButton('Зеркало')
rezkoct = QPushButton('Резкость')
b_w = QPushButton('Ч/Б')
soxr = QPushButton('Сохранить')
cbroc_filtrs = QPushButton('Сбросить фильтры')

line1 = QHBoxLayout()
line2 = QVBoxLayout()
line3 = QVBoxLayout()
line4 = QHBoxLayout()


line2.addWidget(papka)
line2.addWidget(spisok)

line3.addWidget(kartinka)

line4.addWidget(levo)
line4.addWidget(pravo)
line4.addWidget(zerkalo)
line4.addWidget(rezkoct)
line4.addWidget(b_w)
line4.addWidget(soxr)
line4.addWidget(cbroc_filtrs)


line3.addLayout(line4)

line1.addLayout(line2)
line1.addLayout(line3)

main_win.setLayout(line1)




workdir = ''
def chooseWorkdir():
    global workdir
    workdir = QFileDialog.getExistingDirectory()

result = []

def filter(files, extensions):
    for file in files:
        for i in extensions:
            if file.endswith(i):
                result.append(file)
    return result


def showFilenamesList():
    chooseWorkdir()
    extensions = ['.jpg','.jpeg','.png','.gif','.bmp']
    files = os.listdir(workdir)
    n = filter(files,extensions)
    spisok.clear()
    for i in n:
        spisok.addItem(i)




class ImageProcessor():
    def __init__(self):
        self.image = None
        self.filename = None
        self.change = None
        self.save_dir = "Modified/"
        self.original_image = None

    def load_image(self, filename):
        self.filename = filename
        file_path = os.path.join(workdir, self.filename)
        self.image = Image.open(file_path)
        self.original_image = self.image.copy()


    def show_image(self, path):
        pixmapimage = QPixmap(path)
        dlina, vysota = kartinka.width(), kartinka.height()
        scaled_pixmap = pixmapimage.scaled(dlina, vysota, Qt.KeepAspectRatio)
        kartinka.setPixmap(scaled_pixmap)
        kartinka.setVisible(True)

    def do_bw(self):
        self.image = self.image.convert("L")
        self.save_Image()
        image_path = os.path.join(workdir,self.save_dir, self.filename)
        self.show_image(image_path)


    def save_Image(self):
        path = os.path.join(workdir, self.save_dir)
        if not(os.path.exists(path)) or not(os.path.isdir(path)):
            os.mkdir(path)
        name = os.path.join(path, self.filename)
        self.image.save(name)


    def do_flip(self):
        self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
        self.save_Image()
        image_path2 = os.path.join(workdir,self.save_dir, self.filename)
        self.show_image(image_path2)

    def do_rez(self):
        self.image = self.image.filter(SHARPEN)
        self.save_Image()
        image_path3 = os.path.join(workdir,self.save_dir, self.filename)
        self.show_image(image_path3)

    def reset_Image(self):
        self.image = self.original_image.copy()
        self.show_image(os.path.join(workdir, self.filename))

    def do_left(self):
        self.image = self.image.rotate(90)
        self.save_Image()
        image_path4 = os.path.join(workdir,self.save_dir, self.filename)
        self.show_image(image_path4)

    def do_right(self):
        self.image = self.image.rotate(-90)
        self.save_Image()
        image_path5 = os.path.join(workdir,self.save_dir, self.filename)
        self.show_image(image_path5)

    

    





workimage = ImageProcessor()



def showChosenImage():
    if spisok.currentRow() >= 0:
        filename = spisok.currentItem().text()
        workimage.load_image(filename)
        path_image = os.path.join(workdir, workimage.filename)
        workimage.show_image(path_image)


spisok.currentRowChanged.connect(showChosenImage)
b_w.clicked.connect(workimage.do_bw)
soxr.clicked.connect(workimage.save_Image)
zerkalo.clicked.connect(workimage.do_flip)
rezkoct.clicked.connect(workimage.do_rez)
cbroc_filtrs.clicked.connect(workimage.reset_Image)
levo.clicked.connect(workimage.do_left)
pravo.clicked.connect(workimage.do_right)

papka.clicked.connect(showFilenamesList)


main_win.show()
app.exec_()