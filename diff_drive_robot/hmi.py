import sys
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, 
                              QPushButton, QVBoxLayout, QHBoxLayout, 
                              QLabel, QGridLayout, QSlider)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont

class RobotHMI(Node):
    def __init__(self):
        super().__init__('robot_hmi')
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.speed = 0.3
        self.turn = 0.5

    def send(self, linear, angular):
        msg = Twist()
        msg.linear.x = float(linear)
        msg.angular.z = float(angular)
        self.publisher.publish(msg)

class MainWindow(QMainWindow):
    def __init__(self, node):
        super().__init__()
        self.node = node
        self.setWindowTitle("🤖 Diff Drive Robot HMI")
        self.setFixedSize(420, 550)
        self.setStyleSheet("background-color: #1e1e2e; color: white;")

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)

        # Title
        title = QLabel("🤖 Diff Drive Robot HMI")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: white; padding: 10px;")
        layout.addWidget(title)

        # Status
        self.status = QLabel("Status: Ready")
        self.status.setAlignment(Qt.AlignCenter)
        self.status.setFont(QFont("Arial", 11))
        self.status.setStyleSheet("color: #00ff88; padding: 5px;")
        layout.addWidget(self.status)

        # Arrow buttons
        grid_widget = QWidget()
        grid = QGridLayout(grid_widget)
        grid.setSpacing(10)

        btn_style = """
            QPushButton {
                font-size: 24px;
                font-weight: bold;
                border-radius: 10px;
                min-width: 80px;
                min-height: 80px;
            }
            QPushButton:pressed { opacity: 0.7; }
        """

        self.fwd_btn = QPushButton("▲")
        self.fwd_btn.setStyleSheet(btn_style + "QPushButton { background-color: #4CAF50; color: white; }")
        self.fwd_btn.clicked.connect(self.forward)

        self.bwd_btn = QPushButton("▼")
        self.bwd_btn.setStyleSheet(btn_style + "QPushButton { background-color: #FF9800; color: white; }")
        self.bwd_btn.clicked.connect(self.backward)

        self.left_btn = QPushButton("◀")
        self.left_btn.setStyleSheet(btn_style + "QPushButton { background-color: #2196F3; color: white; }")
        self.left_btn.clicked.connect(self.left)

        self.right_btn = QPushButton("▶")
        self.right_btn.setStyleSheet(btn_style + "QPushButton { background-color: #2196F3; color: white; }")
        self.right_btn.clicked.connect(self.right)

        self.stop_btn = QPushButton("■")
        self.stop_btn.setStyleSheet(btn_style + "QPushButton { background-color: #f44336; color: white; }")
        self.stop_btn.clicked.connect(self.stop)

        grid.addWidget(self.fwd_btn, 0, 1)
        grid.addWidget(self.left_btn, 1, 0)
        grid.addWidget(self.stop_btn, 1, 1)
        grid.addWidget(self.right_btn, 1, 2)
        grid.addWidget(self.bwd_btn, 2, 1)

        layout.addWidget(grid_widget)

        # Speed slider
        speed_label = QLabel("Speed Control")
        speed_label.setAlignment(Qt.AlignCenter)
        speed_label.setStyleSheet("color: white; font-size: 13px;")
        layout.addWidget(speed_label)

        self.speed_val = QLabel(f"Speed: {self.node.speed:.1f} m/s")
        self.speed_val.setAlignment(Qt.AlignCenter)
        self.speed_val.setStyleSheet("color: #00ff88; font-size: 12px;")
        layout.addWidget(self.speed_val)

        slider = QSlider(Qt.Horizontal)
        slider.setMinimum(1)
        slider.setMaximum(10)
        slider.setValue(3)
        slider.setStyleSheet("QSlider::handle:horizontal { background: #4CAF50; width: 20px; border-radius: 10px; }")
        slider.valueChanged.connect(self.update_speed)
        layout.addWidget(slider)

        # Hint
        hint = QLabel("Click buttons or use arrow keys to drive\nSpace = Stop")
        hint.setAlignment(Qt.AlignCenter)
        hint.setStyleSheet("color: #888; font-size: 10px;")
        layout.addWidget(hint)

        # ROS timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.spin_ros)
        self.timer.start(100)

        # Keyboard shortcuts
        self.setFocusPolicy(Qt.StrongFocus)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Up:
            self.forward()
        elif event.key() == Qt.Key_Down:
            self.backward()
        elif event.key() == Qt.Key_Left:
            self.left()
        elif event.key() == Qt.Key_Right:
            self.right()
        elif event.key() == Qt.Key_Space:
            self.stop()

    def forward(self):
        self.node.send(self.node.speed, 0.0)
        self.status.setText("Status: Moving Forward ▲")

    def backward(self):
        self.node.send(-self.node.speed, 0.0)
        self.status.setText("Status: Moving Backward ▼")

    def left(self):
        self.node.send(0.0, self.node.turn)
        self.status.setText("Status: Turning Left ◀")

    def right(self):
        self.node.send(0.0, -self.node.turn)
        self.status.setText("Status: Turning Right ▶")

    def stop(self):
        self.node.send(0.0, 0.0)
        self.status.setText("Status: Stopped ■")

    def update_speed(self, value):
        self.node.speed = value / 10.0
        self.speed_val.setText(f"Speed: {self.node.speed:.1f} m/s")

    def spin_ros(self):
        rclpy.spin_once(self.node, timeout_sec=0)

def main():
    rclpy.init()
    node = RobotHMI()
    app = QApplication(sys.argv)
    window = MainWindow(node)
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
