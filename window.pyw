import os
import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QSystemTrayIcon, QMenu
from PySide6.QtGui import QIcon, QAction, QPixmap, QPainter, QColor, QFont, QPen
from PySide6.QtCore import Qt, QUrl
from PySide6.QtWebEngineWidgets import QWebEngineView

class GaokaoWallpaper(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Window)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        self.setWindowTitle("gaokao_countdown")
        
        screen = QApplication.primaryScreen()
        self.setGeometry(screen.geometry())
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        self.web_view = QWebEngineView()
        layout.addWidget(self.web_view)
        
        html_path = os.path.join(os.path.dirname(__file__), 'gaokao_countdown.html')
        self.web_view.setUrl(QUrl.fromLocalFile(html_path))
        
        # 连接加载完成信号，用于注入数据
        self.web_view.loadFinished.connect(self.inject_quotes)

    def inject_quotes(self):
        """读取外部文件并注入到HTML中"""
        current_dir = os.path.dirname(os.path.abspath(__file__))
        txt_path = os.path.join(current_dir, 'quotes.txt')
        
        content = ""
        try:
            if os.path.exists(txt_path):
                with open(txt_path, 'r', encoding='utf-8') as f:
                    content = f.read()
            else:
                # 文件不存在时的默认内容
                default_content = """"""
                
                # 自动创建文件方便后续编辑
                with open(txt_path, 'w', encoding='utf-8') as f:
                    f.write(default_content)
                content = default_content
        except Exception as e:
            print(f"读取文件出错: {e}")
            content = "今日暂无好句——系统"

        # 转义特殊字符，防止JS报错
        content_escaped = content.replace('\\', '\\\\').replace('`', '\\`').replace('$', '\\$')
        
        # 调用HTML中的全局函数
        js_code = f'receiveQuotes(`{content_escaped}`);'
        self.web_view.page().runJavaScript(js_code)

def create_app_icon():
    """程序绘制图标：一个简单的时钟样式"""
    pixmap = QPixmap(64, 64)
    pixmap.fill(Qt.transparent)  # 透明背景
    
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.Antialiasing)
    
    # 绘制圆形边框
    pen = QPen(QColor("#2E86C1"), 3)  # 蓝色边框
    painter.setPen(pen)
    painter.setBrush(QColor("#EBF5FB"))  # 浅蓝色填充
    painter.drawEllipse(4, 4, 56, 56)
    
    # 绘制指针（简单的倒计时符号）
    painter.setPen(QPen(QColor("#1B4F72"), 3, Qt.SolidLine, Qt.RoundCap))
    painter.drawLine(32, 32, 32, 14) # 分针
    painter.drawLine(32, 32, 46, 32) # 时针
    
    painter.end()
    return QIcon(pixmap)

def quitr():
    app.quit()
    sys.exit()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    
    # 关键设置：关闭窗口时程序不退出，依靠托盘退出
    app.setQuitOnLastWindowClosed(False)
    
    widget = GaokaoWallpaper()
    widget.show()
    
    hwnd = widget.winId()
    print(f'窗口句柄: {hwnd:08X}')
    print(f'窗口标题: {widget.windowTitle()}')
    
    # 创建托盘图标
    tray_icon = QSystemTrayIcon()
    
    app_icon = create_app_icon()
    tray_icon.setIcon(app_icon)
    app.setWindowIcon(app_icon) 
    
    tray_icon.setToolTip("高考倒计时")
    tray_menu = QMenu()
    quit_action = QAction("退出", tray_menu)
    quit_action.triggered.connect(quitr)
    tray_menu.addAction(quit_action)
    
    tray_icon.setContextMenu(tray_menu)
    tray_icon.show()
    sys.exit(app.exec())
