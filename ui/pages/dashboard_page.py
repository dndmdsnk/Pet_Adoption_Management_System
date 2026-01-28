from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame
from PySide6.QtCore import Qt

from PySide6.QtCharts import QChart, QChartView, QBarSeries, QBarSet, QBarCategoryAxis
from PySide6.QtGui import QPainter


class StatCard(QFrame):
    def __init__(self, title: str, value: str = "0"):
        super().__init__()
        self.setStyleSheet("""
            QFrame {
                background: white;
                border: 1px solid #e5e7eb;
                border-radius: 14px;
            }
            QLabel#Title { color: #6b7280; font-size: 12px; }
            QLabel#Value { font-size: 24px; font-weight: 700; }
        """)
        self.setMinimumHeight(90)

        lay = QVBoxLayout(self)
        lay.setContentsMargins(14, 12, 14, 12)

        self.lbl_title = QLabel(title)
        self.lbl_title.setObjectName("Title")

        self.lbl_value = QLabel(value)
        self.lbl_value.setObjectName("Value")

        lay.addWidget(self.lbl_title)
        lay.addWidget(self.lbl_value)
        lay.addStretch(1)

    def set_value(self, value: str):
        self.lbl_value.setText(value)


class DashboardPage(QWidget):
    def __init__(self):
        super().__init__()

        root = QVBoxLayout(self)
        root.setContentsMargins(16, 16, 16, 16)
        root.setSpacing(12)

        header = QLabel("System Overview")
        header.setStyleSheet("font-size: 18px; font-weight: 800;")
        sub = QLabel("Live statistics from the database")
        sub.setStyleSheet("color: #6b7280;")

        root.addWidget(header)
        root.addWidget(sub)

        # --- Cards row ---
        cards = QHBoxLayout()
        cards.setSpacing(12)

        self.card_users = StatCard("Total Users", "0")
        self.card_pets = StatCard("Total Pets", "0")
        self.card_adopters = StatCard("Total Adopters", "0")
        self.card_adoptions = StatCard("Total Adoptions", "0")

        cards.addWidget(self.card_users)
        cards.addWidget(self.card_pets)
        cards.addWidget(self.card_adopters)
        cards.addWidget(self.card_adoptions)

        root.addLayout(cards)

        # --- Chart ---
        self.chart = QChart()
        self.chart.setTitle("Pets by Status")
        self.chart.legend().setVisible(False)

        self.chart_view = QChartView(self.chart)
        self.chart_view.setRenderHint(QPainter.Antialiasing)
        self.chart_view.setMinimumHeight(320)
        self.chart_view.setStyleSheet("background: white; border: 1px solid #e5e7eb; border-radius: 14px;")

        root.addWidget(self.chart_view)
        root.addStretch(1)

    def set_counts(self, users: int, pets: int, adopters: int, adoptions: int):
        self.card_users.set_value(str(users))
        self.card_pets.set_value(str(pets))
        self.card_adopters.set_value(str(adopters))
        self.card_adoptions.set_value(str(adoptions))

    def set_pets_by_status_chart(self, status_counts: dict):
        """
        status_counts example:
          {"Available": 5, "Reserved": 2, "Adopted": 10}
        """
        self.chart.removeAllSeries()

        categories = list(status_counts.keys())
        values = [status_counts[k] for k in categories]

        bar_set = QBarSet("Pets")
        bar_set.append(values)

        series = QBarSeries()
        series.append(bar_set)

        self.chart.addSeries(series)

        axis_x = QBarCategoryAxis()
        axis_x.append(categories)

        self.chart.createDefaultAxes()
        self.chart.setAxisX(axis_x, series)
