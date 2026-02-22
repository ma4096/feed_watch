# Source - https://stackoverflow.com/q/66682342
# Posted by mawexi, modified by community. See post 'Timeline' for change history
# Retrieved 2026-02-22, License - CC BY-SA 4.0

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QTextBrowser

class Alert(QWidget):
    def __init__(self, all_news):
        super().__init__()

        self.text_browser = QTextBrowser()
        self.text_browser.setOpenExternalLinks(True)
        self.text_browser.setReadOnly(True)

        for news in all_news:
            self.text_browser.append(f"<a href='{news['link']}'>{news['content']}</a>")

        layout = QVBoxLayout()
        layout.addWidget(self.text_browser)
        self.setLayout(layout)

        self.setWindowTitle("Alert from FeedWatch!")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Alert([{"content": "Hello!", "link": "http://www.tuhh.de"}])
    window.show()
    app.exec_()
