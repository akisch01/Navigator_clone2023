import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtWebEngineWidgets import *
from PyQt5 import QtGui


class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()
        self.setWindowTitle('Web Navigator')
        self.setWindowIcon(QtGui.QIcon('logo.png'))
        self.tab_widget = QTabWidget()
        self.setCentralWidget(self.tab_widget)
        self.create_new_tab("https://google.com")

        self.tab_widget.tabCloseRequested.connect(self.close_tab)

        # Barre d'outils
        navbar = QToolBar()
        self.addToolBar(navbar)

        accueil_btn = QAction('Accueil', self)
        accueil_btn.triggered.connect(self.go_home)
        navbar.addAction(accueil_btn)

        retour_btn = QAction(QtGui.QIcon('arrow-left.png'), 'Retour', self)
        retour_btn.triggered.connect(self.go_back)
        navbar.addAction(retour_btn)

        avancer_btn = QAction(QtGui.QIcon('arrow-right.png'), 'Avancer', self)
        avancer_btn.triggered.connect(self.go_forward)
        navbar.addAction(avancer_btn)

        rafraichir_btn = QAction(QtGui.QIcon('refresh.png'), 'Rafraîchir', self)
        rafraichir_btn.triggered.connect(self.refresh_page)
        navbar.addAction(rafraichir_btn)

        nouvel_onglet_btn = QAction(QtGui.QIcon('new-tab.png'), 'Ouvrir un nouvel onglet', self)
        nouvel_onglet_btn.triggered.connect(self.open_new_tab)
        navbar.addAction(nouvel_onglet_btn)

        self.url_bar = QLineEdit()
        self.url_bar.returnPressed.connect(self.navigate)
        navbar.addWidget(self.url_bar)

    def create_new_tab(self, url='https://google.com'):
        web_view = QWebEngineView()
        web_view.setUrl(QUrl(url))
        domain_name = QUrl(url).host()
        index = self.tab_widget.addTab(web_view, domain_name)

        # Ajouter un bouton de fermeture à l'onglet
        close_button = QPushButton("X")
        close_button.setFixedSize(16, 16)
        close_button.clicked.connect(lambda _, i=index: self.close_tab(i))
        self.tab_widget.tabBar().setTabButton(index, QTabBar.RightSide, close_button)

        self.tab_widget.setCurrentIndex(index)
        web_view.urlChanged.connect(lambda url, wv=web_view: self.update_url(url, wv))

        # Définir l'image d'arrière-plan pour l'onglet
        script = """
        var style = document.createElement('style');
        style.innerHTML = "body { background-image: url('background_image.jpg'); }";
        document.head.appendChild(style);
        """
        web_view.page().runJavaScript(script)

    def close_tab(self, index):
        if index != -1:
            widget = self.tab_widget.widget(index)
            if widget:
                widget.deleteLater()
            self.tab_widget.removeTab(index)

    def go_home(self):
        current_web_view = self.tab_widget.currentWidget()
        if current_web_view:
            current_web_view.setUrl(QUrl('https://google.com'))

    def go_back(self):
        current_web_view = self.tab_widget.currentWidget()
        if current_web_view and current_web_view.history().canGoBack():
            current_web_view.back()

    def go_forward(self):
        current_web_view = self.tab_widget.currentWidget()
        if current_web_view and current_web_view.history().canGoForward():
            current_web_view.forward()

    def refresh_page(self):
        current_web_view = self.tab_widget.currentWidget()
        if current_web_view:
            current_web_view.reload()

    def navigate(self):
        url = self.url_bar.text()
        current_web_view = self.tab_widget.currentWidget()
        if current_web_view:
            current_web_view.setUrl(QUrl(url))

    def update_url(self, url, web_view):
        current_web_view = self.tab_widget.currentWidget()
        if current_web_view == web_view:
            self.url_bar.setText(url.toString())

    def open_new_tab(self):
        default_url = 'https://google.com'  # URL par défaut pour le nouvel onglet
        web_view = QWebEngineView()
        web_view.setUrl(QUrl(default_url))
        domain_name = QUrl(default_url).host()
        index = self.tab_widget.addTab(web_view, domain_name)

        # Ajouter un bouton de fermeture à l'onglet
        close_button = QPushButton("X")
        close_button.setFixedSize(16, 16)
        close_button.clicked.connect(lambda _, i=index: self.close_tab(i))
        self.tab_widget.tabBar().setTabButton(index, QTabBar.RightSide, close_button)

        self.tab_widget.setCurrentIndex(index)
        web_view.urlChanged.connect(lambda url, wv=web_view: self.update_url(url, wv))

        # Définir l'image d'arrière-plan pour l'onglet
        script = """
        var style = document.createElement('style');
        style.innerHTML = "body { background-image: url('background_image.jpg'); }";
        document.head.appendChild(style);
        """
        web_view.page().runJavaScript(script)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.showMaximized()
    sys.exit(app.exec_())
