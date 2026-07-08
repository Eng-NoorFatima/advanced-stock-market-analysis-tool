import sys
import pandas as pd
from sqlalchemy import create_engine
from PyQt6.QtWidgets import QApplication, QMainWindow, QFileDialog, QPushButton, QVBoxLayout, QWidget, QMessageBox

# Function to calculate returns, assumed to be implemented in the same file for clarity
def calculate_returns(df):
    if 'close' not in df.columns:
        raise ValueError("DataFrame must contain a 'close' column for returns calculation.")
    df['Returns'] = df['close'].pct_change()
    df = df.dropna()
    return df

# Function to process CSV and insert into QuestDB
def process_csv(file_path):
    try:
        print(f"Processing file: {file_path}")
        df = pd.read_csv(file_path)
        df = calculate_returns(df)
        print(f"Data before inserting: {df.head()}")

        engine = create_engine('postgresql://admin:quest@localhost:8812/qdb')
        df.to_sql('stocks', engine, if_exists='append', index=False)
        print("Data inserted successfully")

        msg_box = QMessageBox()
        msg_box.setText("Data processed and inserted successfully.")
        msg_box.exec()

    except Exception as e:
        print(f"An error occurred: {e}")
        msg_box = QMessageBox()
        msg_box.setText(f"An error occurred: {e}")
        msg_box.exec()

# PyQt application setup
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Stock Market Data Analysis")
        self.setGeometry(100, 100, 600, 400)
        layout = QVBoxLayout()

        # Import CSV Button
        self.button = QPushButton("Import CSV", self)
        self.button.clicked.connect(self.open_file_dialog)
        layout.addWidget(self.button)

        # Set central widget
        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def open_file_dialog(self):
        file_name, _ = QFileDialog.getOpenFileName(self, "Open CSV File", "", "CSV files (*.csv)")
        if file_name:
            print(f"Selected file: {file_name}")
            process_csv(file_name)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

