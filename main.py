import sys

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QMessageBox,
    QComboBox,
    QRadioButton,
    QButtonGroup,
    QGroupBox,
    QCheckBox
)

from music_merger import MusicMerger


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("LoFi Studio")
        self.setFixedSize(400, 320)

        self.merger = MusicMerger()

        self.merger.add_folder("music")

        layout = QVBoxLayout()

        # ===========================
        # TARGET DURATION
        # ===========================

        title = QLabel("Target Duration")
        layout.addWidget(title)

        self.combo = QComboBox()

        self.combo.addItem("30 Minutes", 30)
        self.combo.addItem("1 Hour", 60)
        self.combo.addItem("1 Hour 30 Minutes", 90)
        self.combo.addItem("2 Hours", 120)
        self.combo.addItem("2 Hours 30 Minutes", 150)
        self.combo.addItem("3 Hours", 180)

        layout.addWidget(self.combo)

        # ===========================
        # PLAYLIST MODE
        # ===========================

        playlist_group = QGroupBox("Playlist Mode")

        playlist_layout = QVBoxLayout()

        self.smart_shuffle = QRadioButton("Smart Shuffle")
        self.manual_order = QRadioButton("Manual Order")

        self.smart_shuffle.setChecked(True)

        self.mode_group = QButtonGroup()

        self.mode_group.addButton(self.smart_shuffle)
        self.mode_group.addButton(self.manual_order)

        playlist_layout.addWidget(self.smart_shuffle)
        playlist_layout.addWidget(self.manual_order)

        playlist_group.setLayout(playlist_layout)

        layout.addWidget(playlist_group)

        # ===========================
        # OPTIONS
        # ===========================

        option_group = QGroupBox("Options")

        option_layout = QVBoxLayout()

        self.repeat_song = QCheckBox("Repeat Songs")
        self.repeat_song.setChecked(True)

        option_layout.addWidget(self.repeat_song)

        option_group.setLayout(option_layout)

        layout.addWidget(option_group)

        # ===========================
        # BUTTON
        # ===========================

        self.button = QPushButton("Generate MP3")
        self.button.clicked.connect(self.generate)

        layout.addWidget(self.button)

        self.setLayout(layout)

    def generate(self):

        minutes = self.combo.currentData()

        random_order = self.smart_shuffle.isChecked()

        repeat_song = self.repeat_song.isChecked()

        print("---------------------------")
        print("Duration :", minutes)
        print("Smart Shuffle :", random_order)
        print("Manual Order :", self.manual_order.isChecked())
        print("Repeat Songs :", repeat_song)
        print("---------------------------")

        playlist = self.merger.create_playlist(
            target_minutes=minutes,
            random_order=random_order,
            repeat_song=repeat_song
        )

        output = f"output/LoFi {minutes} Minutes.mp3"

        self.merger.export_mp3(
            playlist,
            output
        )

        QMessageBox.information(
            self,
            "Finished",
            f"Export Success\n\n{output}"
        )


app = QApplication(sys.argv)

window = MainWindow()

window.show()

app.exec()