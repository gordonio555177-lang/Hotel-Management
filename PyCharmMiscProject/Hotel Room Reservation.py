import sys
import datetime
import os
import mysql.connector
import hashlib
import secrets
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QLineEdit, QPushButton, QMessageBox, QFrame, QComboBox,
                             QSpinBox, QTableWidget, QTableWidgetItem, QDialog, QTextEdit,
                             QListWidget, QGridLayout, QScrollArea, QRadioButton, QButtonGroup,
                             QTabWidget, QHeaderView, QDateEdit, QTimeEdit, QCheckBox)
from PyQt6.QtCore import Qt, QDate, QTime
from PyQt6.QtGui import QPixmap, QFont, QIcon, QShortcut, QKeySequence
import matplotlib

matplotlib.use("Qt5Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


# Database Connection - FIXED services column issue
def connect_db():
    try:
        conn = mysql.connector.connect(host="localhost", user="root", password="")
        cursor = conn.cursor(buffered=True)

        cursor.execute("CREATE DATABASE IF NOT EXISTS hotel_reservation_system")
        conn.database = "hotel_reservation_system"

        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS users
                       (
                           id
                           INT
                           AUTO_INCREMENT
                           PRIMARY
                           KEY,
                           username
                           VARCHAR
                       (
                           50
                       ) UNIQUE,
                           password VARCHAR
                       (
                           255
                       )
                           )
                       """)

        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS admins
                       (
                           id
                           INT
                           AUTO_INCREMENT
                           PRIMARY
                           KEY,
                           username
                           VARCHAR
                       (
                           50
                       ) UNIQUE,
                           password VARCHAR
                       (
                           255
                       )
                           )
                       """)

        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS bookings
                       (
                           id
                           INT
                           AUTO_INCREMENT
                           PRIMARY
                           KEY,
                           username
                           VARCHAR
                       (
                           50
                       ),
                           guest_name VARCHAR
                       (
                           255
                       ),
                           hotel_name VARCHAR
                       (
                           100
                       ),
                           guests INT,
                           nights FLOAT,
                           checkin_date DATE,
                           checkin_time TIME,
                           checkout_date DATE,
                           checkout_time TIME,
                           payment_method VARCHAR
                       (
                           50
                       ),
                           total_price FLOAT,
                           booking_date DATE,
                           status VARCHAR
                       (
                           50
                       ) DEFAULT 'Pending',
                           receipt_code VARCHAR
                       (
                           20
                       ) UNIQUE,
                           services TEXT
                           )
                       """)

        # Check if services column exists, if not add it
        cursor.execute("""
                       SELECT COUNT(*)
                       FROM information_schema.COLUMNS
                       WHERE TABLE_SCHEMA = 'hotel_reservation_system'
                         AND TABLE_NAME = 'bookings'
                         AND COLUMN_NAME = 'services'
                       """)
        if cursor.fetchone()[0] == 0:
            cursor.execute("ALTER TABLE bookings ADD COLUMN services TEXT")
            print("Added services column to bookings table")

        # Check if receipt_code column exists, if not add it
        cursor.execute("""
                       SELECT COUNT(*)
                       FROM information_schema.COLUMNS
                       WHERE TABLE_SCHEMA = 'hotel_reservation_system'
                         AND TABLE_NAME = 'bookings'
                         AND COLUMN_NAME = 'receipt_code'
                       """)
        if cursor.fetchone()[0] == 0:
            cursor.execute("ALTER TABLE bookings ADD COLUMN receipt_code VARCHAR(20) UNIQUE")
            print("Added receipt_code column to bookings table")

        cursor.execute("SELECT * FROM admins WHERE username=%s", ("Gerude",))
        if not cursor.fetchone():
            cursor.execute("INSERT INTO admins (username, password) VALUES (%s, %s)", ("Gerude", "123qwe"))
            conn.commit()

        conn.commit()
        return conn
    except mysql.connector.Error as e:
        QMessageBox.critical(None, "Database Error", f"Error connecting to MySQL:\n{e}")
        return None


conn = connect_db()
cursor = conn.cursor(buffered=True) if conn else None

# Hotel Data - Only Davao with 10 specific hotels
hotel_data = {
    "Davao": [
        {"name": "Seda Abreeza Hotel", "rating": 4.6, "price": 4500, "location": "J.P. Laurel Avenue, Bajada",
         "desc": "Modern hotel with pool and buffet breakfast near Abreeza Mall"},
        {"name": "dusitD2 Davao", "rating": 4.8, "price": 5200, "location": "Lanang",
         "desc": "Luxury stay with elegant rooms and spa in Lanang business district"},
        {"name": "Park Inn by Radisson Davao", "rating": 4.5, "price": 3800, "location": "Claro M. Recto Street",
         "desc": "Contemporary hotel with city views and event spaces"},
        {"name": "Waterfront Insular Hotel Davao", "rating": 4.3, "price": 3200, "location": "Lanang",
         "desc": "Beachfront hotel with pool and casino facilities"},
        {"name": "Apo View Hotel Davao", "rating": 4.2, "price": 2800, "location": "J. Camus Street",
         "desc": "Historic hotel with garden and pool in city center"},
        {"name": "Grand Menseng Hotel", "rating": 4.4, "price": 3500, "location": "Magallanes Street",
         "desc": "Boutique hotel with modern amenities and restaurant"},
        {"name": "The Royal Mandaya Hotel", "rating": 4.7, "price": 4800, "location": "Palma Gil Street",
         "desc": "Upscale hotel with luxury suites and business center"},
        {"name": "Microtel by Wyndham Davao", "rating": 4.1, "price": 2600, "location": "Damosa Gateway",
         "desc": "Comfortable budget hotel with essential amenities"},
        {"name": "Davao Doctors Hotel", "rating": 4.0, "price": 3000, "location": "E. Quirino Avenue",
         "desc": "Hotel connected to medical facility with wellness services"},
        {"name": "Green Windows Dormitel", "rating": 3.9, "price": 1200, "location": "Montevista Building",
         "desc": "Budget-friendly accommodation with dormitory options"}
    ]
}

# Hotel Services
hotel_services = {
    "Breakfast Buffet": 350,
    "Airport Transfer": 600,
    "Spa Treatment": 1200,
    "Laundry Service": 200,
    "Room Service": 150,
    "Swimming Pool Access": 0,
    "Gym Access": 0,
    "WiFi": 0,
    "Parking": 0,
    "Tour Arrangement": 800
}


def generate_receipt_code():
    """Generate unique receipt code with date and random component"""
    date_part = datetime.datetime.now().strftime("%Y%m%d")
    random_part = secrets.token_hex(3).upper()
    return f"RC{date_part}{random_part}"


# Enhanced Receipt Dialog
class ReceiptDialog(QDialog):
    def __init__(self, parent, booking_data):
        super().__init__(parent)
        self.booking_data = booking_data

        self.setWindowTitle("Booking Receipt")
        self.setFixedSize(500, 700)
        self.setStyleSheet("""
            QDialog {
                background-color: #ffffff;
                font-family: Arial;
            }
        """)

        layout = QVBoxLayout()

        # Header
        header = QLabel("🏨 HOTEL BOOKING RECEIPT")
        header.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        header.setStyleSheet("color: #0078D7; padding: 15px; background-color: #f0f6ff; border-radius: 5px;")
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(header)

        # Important notice
        notice = QLabel("⚠️ IMPORTANT: Save this receipt code for future reference")
        notice.setFont(QFont("Arial", 10, QFont.Weight.Bold))
        notice.setStyleSheet(
            "color: #dc3545; background-color: #ffe6e6; padding: 10px; border: 1px solid #dc3545; border-radius: 5px;")
        notice.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(notice)

        # Receipt content
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("background-color: white; border: 1px solid #ddd;")
        content = QWidget()
        content_layout = QVBoxLayout(content)

        receipt_text = QTextEdit()
        receipt_text.setReadOnly(True)
        receipt_text.setFont(QFont("Courier New", 10))
        receipt_text.setStyleSheet("border: none; background-color: white; padding: 10px;")

        # Generate receipt content
        receipt_content = self.generate_receipt()
        receipt_text.setText(receipt_content)

        content_layout.addWidget(receipt_text)
        scroll.setWidget(content)
        layout.addWidget(scroll)

        # Buttons
        btn_layout = QHBoxLayout()

        close_btn = QPushButton("Close")
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #6c757d;
                color: white;
                padding: 10px 20px;
                font-weight: bold;
                border-radius: 5px;
                border: none;
            }
            QPushButton:hover {
                background-color: #5a6268;
            }
        """)
        close_btn.clicked.connect(self.accept)

        btn_layout.addWidget(close_btn)
        layout.addLayout(btn_layout)

        self.setLayout(layout)

    def generate_receipt(self):
        booking = self.booking_data
        line = "=" * 55
        today = datetime.datetime.now().strftime("%B %d, %Y at %I:%M %p")

        # Calculate room price
        room_price = booking['total_price'] / (1.12)  # Remove VAT and service charge for base calculation
        vat = room_price * 0.12
        service_charge = booking.get('service_charge', 0)

        # Parse services
        services_text = ""
        if booking.get('services'):
            services_list = booking['services'].split(';')
            for service in services_list:
                if service and ':' in service:
                    service_name, service_price = service.split(':')
                    services_text += f"  {service_name}: ₱{float(service_price):,.2f}\n"

        receipt = f"""
{line}
            HOTEL BOOKING RECEIPT
{line}
RECEIPT CODE: {booking['receipt_code']}
Date Generated: {today}
{line}
CUSTOMER INFORMATION:
Account: {booking['username']}
Guest Name: {booking['guest_name']}

BOOKING DETAILS:
Hotel: {booking['hotel_name']}
Location: {booking.get('hotel_location', 'Davao City')}
Guests: {booking['guests']}
Nights: {booking['nights']}
Check-in: {booking['checkin_date']} at {booking['checkin_time']}
Check-out: {booking['checkout_date']} at {booking['checkout_time']}
Payment Method: {booking['payment_method']}
Status: {booking['status']}
{line}
BREAKDOWN:
Room ({booking['nights']} nights): ₱{room_price:,.2f}
Services:
{services_text if services_text else "  No additional services"}
Service Charge: ₱{service_charge:,.2f}
VAT (12%): ₱{vat:,.2f}
{line}
TOTAL AMOUNT: ₱{booking['total_price']:,.2f}
{line}
IMPORTANT REMINDERS:
• Present this receipt code at check-in: {booking['receipt_code']}
• Check-in time: {booking['checkin_time']}
• Check-out time: {booking['checkout_time']}
• Keep this receipt code safe for any inquiries
{line}
For inquiries, contact:
📞 +63 912 345 6789
📧 support@davaohotels.com
{line}
        """
        return receipt


# Enhanced Booking Details Dialog with Time Selection
class SimpleBookingDialog(QDialog):
    def __init__(self, parent, username, hotel_name, hotel_location):
        super().__init__(parent)
        self.username = username
        self.hotel_name = hotel_name
        self.hotel_location = hotel_location
        self.booking_id = None
        self.selected_services = {}

        self.setWindowTitle(f"Book {hotel_name}")
        self.setFixedSize(500, 700)
        self.setStyleSheet("""
            QDialog {
                background-color: #ffffff;
                font-family: Arial;
            }
        """)

        layout = QVBoxLayout()

        title = QLabel(f"Booking: {hotel_name}")
        title.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        title.setStyleSheet("color: #0078D7; padding: 10px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        location_label = QLabel(f"📍 {hotel_location}")
        location_label.setStyleSheet("color: #666; font-size: 12px; padding: 5px;")
        location_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(location_label)

        # Guest Information
        layout.addWidget(QLabel("Guest Full Name:"))
        self.guest_name = QLineEdit()
        self.guest_name.setPlaceholderText("Enter full name as shown in ID")
        self.guest_name.setStyleSheet("padding: 8px; border: 1px solid #ddd; border-radius: 3px;")
        layout.addWidget(self.guest_name)

        # Date and Time Selection
        time_layout = QGridLayout()

        time_layout.addWidget(QLabel("Check-in Date:"), 0, 0)
        self.checkin_date = QDateEdit()
        self.checkin_date.setDate(QDate.currentDate())
        self.checkin_date.setMinimumDate(QDate.currentDate())
        self.checkin_date.setCalendarPopup(True)
        self.checkin_date.setStyleSheet("padding: 8px; border: 1px solid #ddd; border-radius: 3px;")
        time_layout.addWidget(self.checkin_date, 0, 1)

        time_layout.addWidget(QLabel("Check-in Time:"), 1, 0)
        self.checkin_time = QTimeEdit()
        self.checkin_time.setTime(QTime(14, 0))  # 2:00 PM standard check-in
        self.checkin_time.setTimeRange(QTime(12, 0), QTime(23, 59))
        self.checkin_time.setStyleSheet("padding: 8px; border: 1px solid #ddd; border-radius: 3px;")
        time_layout.addWidget(self.checkin_time, 1, 1)

        time_layout.addWidget(QLabel("Check-out Date:"), 2, 0)
        self.checkout_date = QDateEdit()
        self.checkout_date.setDate(QDate.currentDate().addDays(1))
        self.checkout_date.setMinimumDate(QDate.currentDate().addDays(1))
        self.checkout_date.setCalendarPopup(True)
        self.checkout_date.setStyleSheet("padding: 8px; border: 1px solid #ddd; border-radius: 3px;")
        time_layout.addWidget(self.checkout_date, 2, 1)

        time_layout.addWidget(QLabel("Check-out Time:"), 3, 0)
        self.checkout_time = QTimeEdit()
        self.checkout_time.setTime(QTime(12, 0))  # 12:00 PM standard check-out
        self.checkout_time.setTimeRange(QTime(0, 0), QTime(12, 0))
        self.checkout_time.setStyleSheet("padding: 8px; border: 1px solid #ddd; border-radius: 3px;")
        time_layout.addWidget(self.checkout_time, 3, 1)

        layout.addLayout(time_layout)

        # Guest details
        layout.addWidget(QLabel("Number of Guests:"))
        self.guests = QSpinBox()
        self.guests.setMinimum(1)
        self.guests.setMaximum(10)
        self.guests.setValue(1)
        self.guests.setStyleSheet("padding: 8px; border: 1px solid #ddd; border-radius: 3px;")
        layout.addWidget(self.guests)

        layout.addWidget(QLabel("Number of Nights:"))
        self.nights = QSpinBox()
        self.nights.setMinimum(1)
        self.nights.setMaximum(30)
        self.nights.setValue(1)
        self.nights.setStyleSheet("padding: 8px; border: 1px solid #ddd; border-radius: 3px;")
        layout.addWidget(self.nights)

        # Services Selection
        layout.addWidget(QLabel("Additional Services:"))
        services_scroll = QScrollArea()
        services_scroll.setFixedHeight(150)
        services_scroll.setStyleSheet("border: 1px solid #ddd; border-radius: 3px;")
        services_widget = QWidget()
        services_layout = QVBoxLayout(services_widget)

        for service, price in hotel_services.items():
            service_checkbox = QCheckBox(f"{service} - ₱{price:,.2f}" if price > 0 else f"{service} - FREE")
            service_checkbox.service_name = service
            service_checkbox.service_price = price
            service_checkbox.setStyleSheet("padding: 5px;")
            service_checkbox.toggled.connect(self.update_services)
            services_layout.addWidget(service_checkbox)

        services_scroll.setWidget(services_widget)
        layout.addWidget(services_scroll)

        # Payment Method
        layout.addWidget(QLabel("Payment Method:"))
        self.payment_method = QComboBox()
        self.payment_method.addItems(["Cash on Arrival", "GCash", "Credit Card", "PayMaya", "Bank Transfer"])
        self.payment_method.setStyleSheet("padding: 8px; border: 1px solid #ddd; border-radius: 3px;")
        layout.addWidget(self.payment_method)

        # Calculate and show price
        self.price_label = QLabel("Total Price: ₱0.00")
        self.price_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        self.price_label.setStyleSheet(
            "color: green; background-color: #f0f8f0; padding: 10px; border-radius: 5px; border: 1px solid #28a745;")
        layout.addWidget(self.price_label)

        # Connect signals
        self.nights.valueChanged.connect(self.update_price)
        self.guests.valueChanged.connect(self.update_price)
        self.checkin_date.dateChanged.connect(self.update_nights)
        self.checkout_date.dateChanged.connect(self.update_nights)

        # Buttons
        btn_layout = QHBoxLayout()
        book_btn = QPushButton("Confirm Booking")
        book_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078D7;
                color: white;
                padding: 12px 20px;
                font-weight: bold;
                border-radius: 5px;
                border: none;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
        """)
        book_btn.clicked.connect(self.confirm_booking)

        cancel_btn = QPushButton("Cancel")
        cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #6c757d;
                color: white;
                padding: 12px 20px;
                font-weight: bold;
                border-radius: 5px;
                border: none;
            }
            QPushButton:hover {
                background-color: #5a6268;
            }
        """)
        cancel_btn.clicked.connect(self.reject)

        btn_layout.addWidget(book_btn)
        btn_layout.addWidget(cancel_btn)
        layout.addLayout(btn_layout)

        self.setLayout(layout)
        self.update_price()

    def update_nights(self):
        checkin = self.checkin_date.date()
        checkout = self.checkout_date.date()
        nights = checkin.daysTo(checkout)
        if nights > 0:
            self.nights.setValue(nights)

    def update_services(self):
        sender = self.sender()
        if sender.isChecked():
            self.selected_services[sender.service_name] = sender.service_price
        else:
            self.selected_services.pop(sender.service_name, None)
        self.update_price()

    def update_price(self):
        # Get base hotel price
        hotel_price = next((hotel['price'] for hotel in hotel_data['Davao'] if hotel['name'] == self.hotel_name), 2000)
        base_price = hotel_price * self.nights.value() * self.guests.value()

        # Add services
        services_total = sum(self.selected_services.values())

        # Calculate total with VAT and service charge
        service_charge = base_price * 0.10  # 10% service charge
        vat = (base_price + service_charge + services_total) * 0.12  # 12% VAT

        total_price = base_price + service_charge + services_total + vat
        self.price_label.setText(f"Total Price: ₱{total_price:,.2f}")

    def confirm_booking(self):
        guest_name = self.guest_name.text().strip()
        if not guest_name:
            QMessageBox.warning(self, "Input Error", "Please enter guest name.")
            return

        # Validate dates
        if self.checkin_date.date() >= self.checkout_date.date():
            QMessageBox.warning(self, "Date Error", "Check-out date must be after check-in date.")
            return

        try:
            # Calculate final price
            hotel_price = next((hotel['price'] for hotel in hotel_data['Davao'] if hotel['name'] == self.hotel_name),
                               2000)
            base_price = hotel_price * self.nights.value() * self.guests.value()
            services_total = sum(self.selected_services.values())
            service_charge = base_price * 0.10
            vat = (base_price + service_charge + services_total) * 0.12
            total_price = base_price + service_charge + services_total + vat

            # Prepare services string
            services_str = ";".join([f"{name}:{price}" for name, price in self.selected_services.items()])

            # Generate receipt code
            receipt_code = generate_receipt_code()

            # Insert booking with receipt code and services
            cursor.execute("""
                           INSERT INTO bookings (username, guest_name, hotel_name, guests, nights,
                                                 checkin_date, checkin_time, checkout_date, checkout_time,
                                                 payment_method, total_price, booking_date, status, receipt_code,
                                                 services)
                           VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, CURDATE(), 'Pending', %s, %s)
                           """, (
                               self.username, guest_name, self.hotel_name, self.guests.value(),
                               self.nights.value(), self.checkin_date.date().toPyDate(),
                               self.checkin_time.time().toPyTime(), self.checkout_date.date().toPyDate(),
                               self.checkout_time.time().toPyTime(), self.payment_method.currentText(),
                               total_price, receipt_code, services_str
                           ))

            self.booking_id = cursor.lastrowid
            conn.commit()

            # Show receipt
            booking_data = {
                'id': self.booking_id,
                'username': self.username,
                'guest_name': guest_name,
                'hotel_name': self.hotel_name,
                'hotel_location': self.hotel_location,
                'guests': self.guests.value(),
                'nights': self.nights.value(),
                'checkin_date': self.checkin_date.date().toString("yyyy-MM-dd"),
                'checkin_time': self.checkin_time.time().toString("hh:mm AP"),
                'checkout_date': self.checkout_date.date().toString("yyyy-MM-dd"),
                'checkout_time': self.checkout_time.time().toString("hh:mm AP"),
                'payment_method': self.payment_method.currentText(),
                'total_price': total_price,
                'status': 'Pending',
                'receipt_code': receipt_code,
                'services': services_str,
                'service_charge': service_charge
            }

            QMessageBox.information(self, "Success",
                                    f"Booking confirmed!\nReceipt Code: {receipt_code}\nTotal: ₱{total_price:,.2f}")

            # Show receipt
            receipt_dialog = ReceiptDialog(self, booking_data)
            self.accept()
            receipt_dialog.exec()

        except mysql.connector.Error as e:
            QMessageBox.critical(self, "Error", f"Failed to save booking: {str(e)}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save booking: {str(e)}")


# SIMPLIFIED Hotels Display Dialog
class SimpleHotelsDialog(QDialog):
    def __init__(self, parent, username):
        super().__init__(parent)
        self.username = username

        self.setWindowTitle("Hotels in Davao")
        self.setFixedSize(700, 600)
        self.setStyleSheet("""
            QDialog {
                background-color: #ffffff;
                font-family: Arial;
            }
        """)

        layout = QVBoxLayout()

        title = QLabel("🏨 Available Hotels in Davao City")
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        title.setStyleSheet("color: #0078D7; padding: 10px; background-color: #f0f6ff; border-radius: 5px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        # Create a scroll area for hotels
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: 1px solid #ddd; border-radius: 5px;")
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)

        hotels = hotel_data.get("Davao", [])

        for hotel in hotels:
            hotel_frame = QFrame()
            hotel_frame.setStyleSheet("""
                QFrame {
                    background-color: #f8f9fa;
                    border: 2px solid #dee2e6;
                    border-radius: 8px;
                    padding: 15px;
                    margin: 8px;
                }
                QFrame:hover {
                    background-color: #e9ecef;
                    border: 2px solid #0078D7;
                }
            """)
            hotel_layout = QVBoxLayout(hotel_frame)

            # Hotel name and rating
            name_layout = QHBoxLayout()
            name_label = QLabel(hotel["name"])
            name_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
            name_label.setStyleSheet("color: #2c3e50;")
            name_layout.addWidget(name_label)

            rating_label = QLabel(f"⭐ {hotel['rating']}")
            rating_label.setStyleSheet("color: #f39c12; font-weight: bold;")
            name_layout.addWidget(rating_label)

            price_label = QLabel(f"₱{hotel['price']:,}/night")
            price_label.setStyleSheet("color: #27ae60; font-weight: bold;")
            name_layout.addWidget(price_label)

            name_layout.addStretch()
            hotel_layout.addLayout(name_layout)

            # Location
            location_label = QLabel(f"📍 {hotel['location']}")
            location_label.setStyleSheet("color: #666; font-size: 11px;")
            hotel_layout.addWidget(location_label)

            # Description
            desc_label = QLabel(hotel["desc"])
            desc_label.setStyleSheet("color: #7f8c8d; font-size: 11px;")
            desc_label.setWordWrap(True)
            hotel_layout.addWidget(desc_label)

            # Book button
            book_btn = QPushButton("Book Now")
            book_btn.setStyleSheet("""
                QPushButton {
                    background-color: #0078D7;
                    color: white;
                    padding: 8px 15px;
                    font-weight: bold;
                    border-radius: 5px;
                    max-width: 120px;
                    border: none;
                }
                QPushButton:hover {
                    background-color: #0056b3;
                }
            """)
            book_btn.clicked.connect(lambda checked, h=hotel["name"], l=hotel["location"]: self.book_hotel(h, l))
            hotel_layout.addWidget(book_btn)

            scroll_layout.addWidget(hotel_frame)

        scroll.setWidget(scroll_content)
        layout.addWidget(scroll)

        close_btn = QPushButton("Close")
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #6c757d;
                color: white;
                padding: 10px 20px;
                font-weight: bold;
                border-radius: 5px;
                border: none;
            }
            QPushButton:hover {
                background-color: #5a6268;
            }
        """)
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn)

        self.setLayout(layout)

    def book_hotel(self, hotel_name, hotel_location):
        self.accept()
        booking_dialog = SimpleBookingDialog(self.parent(), self.username, hotel_name, hotel_location)
        booking_dialog.exec()


# Check Receipt Dialog
class CheckReceiptDialog(QDialog):
    def __init__(self, parent, username):
        super().__init__(parent)
        self.username = username

        self.setWindowTitle("Check Booking Receipt")
        self.setFixedSize(400, 200)
        self.setStyleSheet("""
            QDialog {
                background-color: #ffffff;
                font-family: Arial;
            }
        """)

        layout = QVBoxLayout()

        title = QLabel("🔍 Check Booking Receipt")
        title.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        title.setStyleSheet("color: #0078D7; padding: 10px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        layout.addWidget(QLabel("Enter Receipt Code:"))
        self.receipt_code = QLineEdit()
        self.receipt_code.setPlaceholderText("e.g., RC20241201A1B2C3")
        self.receipt_code.setStyleSheet("padding: 8px; border: 1px solid #ddd; border-radius: 3px;")
        layout.addWidget(self.receipt_code)

        btn_layout = QHBoxLayout()
        check_btn = QPushButton("Check Receipt")
        check_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078D7;
                color: white;
                padding: 10px 20px;
                font-weight: bold;
                border-radius: 5px;
                border: none;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
        """)
        check_btn.clicked.connect(self.check_receipt)

        cancel_btn = QPushButton("Cancel")
        cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #6c757d;
                color: white;
                padding: 10px 20px;
                font-weight: bold;
                border-radius: 5px;
                border: none;
            }
            QPushButton:hover {
                background-color: #5a6268;
            }
        """)
        cancel_btn.clicked.connect(self.reject)

        btn_layout.addWidget(check_btn)
        btn_layout.addWidget(cancel_btn)
        layout.addLayout(btn_layout)

        self.setLayout(layout)

    def check_receipt(self):
        receipt_code = self.receipt_code.text().strip()
        if not receipt_code:
            QMessageBox.warning(self, "Input Error", "Please enter receipt code.")
            return

        try:
            cursor.execute("""
                           SELECT *
                           FROM bookings
                           WHERE receipt_code = %s
                             AND (username = %s OR %s IN (SELECT username FROM admins))
                           """, (receipt_code, self.username, self.username))

            booking_data = cursor.fetchone()

            if booking_data:
                # Get column count to handle different table structures
                cursor.execute("DESCRIBE bookings")
                columns = [column[0] for column in cursor.fetchall()]

                booking_dict = {
                    'id': booking_data[0],
                    'username': booking_data[1],
                    'guest_name': booking_data[2],
                    'hotel_name': booking_data[3],
                    'guests': booking_data[4],
                    'nights': booking_data[5],
                    'checkin_date': booking_data[6].strftime("%Y-%m-%d") if booking_data[6] else "N/A",
                    'checkin_time': booking_data[7].strftime("%I:%M %p") if booking_data[7] else "N/A",
                    'checkout_date': booking_data[8].strftime("%Y-%m-%d") if booking_data[8] else "N/A",
                    'checkout_time': booking_data[9].strftime("%I:%M %p") if booking_data[9] else "N/A",
                    'payment_method': booking_data[10],
                    'total_price': booking_data[11],
                    'status': booking_data[13] if len(booking_data) > 13 else "Pending",
                    'receipt_code': booking_data[14] if len(booking_data) > 14 else receipt_code,
                    'services': booking_data[15] if len(booking_data) > 15 else ""
                }

                receipt_dialog = ReceiptDialog(self, booking_dict)
                self.accept()
                receipt_dialog.exec()
            else:
                QMessageBox.warning(self, "Not Found",
                                    "Receipt code not found or you don't have permission to view it.")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to check receipt: {str(e)}")


# UPDATED Analytical Dashboard with Clickable Status Boxes
class AnalyticalDashboard(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Analytical Dashboard - Davao Hotels")
        self.setFixedSize(1200, 800)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        central_widget.setStyleSheet("""
            QWidget {
                background-color: #f8f9fa;
                font-family: Arial;
            }
        """)

        layout = QVBoxLayout()

        # Header
        header = QLabel("📊 Analytical Dashboard - Davao Hotels")
        header.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        header.setStyleSheet(
            "color: #2c3e50; padding: 20px; background-color: white; border-radius: 10px; margin: 10px;")
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(header)

        # Status Boxes (7 boxes) - NOW CLICKABLE
        status_frame = QFrame()
        status_frame.setStyleSheet("background-color: white; border-radius: 10px; margin: 10px; padding: 10px;")
        status_layout = QGridLayout()

        self.status_data = [
            {"name": "Pending", "color": "#FFC107", "count": 0},
            {"name": "Done Payment", "color": "#28A745", "count": 0},
            {"name": "Checked-In", "color": "#17A2B8", "count": 0},
            {"name": "Checked-Out", "color": "#007BFF", "count": 0},
            {"name": "Cancelled", "color": "#DC3545", "count": 0},
            {"name": "No-Show", "color": "#6C757D", "count": 0},
            {"name": "Refunded", "color": "#6F42C1", "count": 0}
        ]

        self.status_widgets = []

        for i, status in enumerate(self.status_data):
            status_widget = self.create_status_box(status["name"], status["color"], status["count"])
            status_layout.addWidget(status_widget, i // 4, i % 4)
            self.status_widgets.append(status_widget)

        status_frame.setLayout(status_layout)
        layout.addWidget(status_frame)

        # Charts and Statistics
        stats_frame = QFrame()
        stats_frame.setStyleSheet("background-color: white; border-radius: 10px; margin: 10px; padding: 15px;")
        stats_layout = QHBoxLayout()

        # Left side - Pie chart
        left_widget = QWidget()
        left_layout = QVBoxLayout()

        chart_label = QLabel("Booking Status Distribution")
        chart_label.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        chart_label.setStyleSheet("color: #2c3e50; padding: 10px;")
        left_layout.addWidget(chart_label)

        self.figure = Figure(figsize=(8, 6), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        left_layout.addWidget(self.canvas)

        left_widget.setLayout(left_layout)
        stats_layout.addWidget(left_widget)

        # Right side - Statistics
        right_widget = QWidget()
        right_layout = QVBoxLayout()

        stats_label = QLabel("📈 Statistics")
        stats_label.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        stats_label.setStyleSheet("color: #2c3e50; padding: 10px;")
        right_layout.addWidget(stats_label)

        self.total_revenue_label = QLabel("Total Revenue: ₱0.00")
        self.total_revenue_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        self.total_revenue_label.setStyleSheet(
            "color: #28a745; padding: 8px; background-color: #f0f8f0; border-radius: 5px;")
        right_layout.addWidget(self.total_revenue_label)

        self.total_bookings_label = QLabel("Total Bookings: 0")
        self.total_bookings_label.setFont(QFont("Arial", 12))
        self.total_bookings_label.setStyleSheet("padding: 8px; background-color: #f8f9fa; border-radius: 5px;")
        right_layout.addWidget(self.total_bookings_label)

        self.avg_booking_label = QLabel("Average Booking: ₱0.00")
        self.avg_booking_label.setFont(QFont("Arial", 12))
        self.avg_booking_label.setStyleSheet("padding: 8px; background-color: #f8f9fa; border-radius: 5px;")
        right_layout.addWidget(self.avg_booking_label)

        right_widget.setLayout(right_layout)
        stats_layout.addWidget(right_widget)

        stats_frame.setLayout(stats_layout)
        layout.addWidget(stats_frame)

        # Refresh button
        refresh_btn = QPushButton("🔄 Refresh Data")
        refresh_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078D7;
                color: white;
                padding: 15px 25px;
                font-weight: bold;
                border-radius: 5px;
                font-size: 14px;
                border: none;
                margin: 10px;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
        """)
        refresh_btn.clicked.connect(self.load_data)
        layout.addWidget(refresh_btn)

        central_widget.setLayout(layout)

        # Load initial data
        self.load_data()

    def create_status_box(self, name, color, count):
        widget = QFrame()
        widget.setStyleSheet(f"""
            QFrame {{
                background-color: {color};
                border-radius: 10px;
                padding: 20px;
                cursor: pointer;
            }}
            QFrame:hover {{
                opacity: 0.9;
                border: 2px solid #2c3e50;
            }}
        """)

        # Make it clickable
        widget.mousePressEvent = lambda event: self.show_status_details(name)

        layout = QVBoxLayout()

        name_label = QLabel(name)
        name_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        name_label.setStyleSheet("color: white;")
        name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(name_label)

        count_label = QLabel(str(count))
        count_label.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        count_label.setStyleSheet("color: white;")
        count_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(count_label)

        widget.setLayout(layout)
        return widget

    def show_status_details(self, status_name):
        """Show detailed booking information for the selected status"""
        try:
            cursor.execute("""
                           SELECT guest_name,
                                  hotel_name,
                                  guests,
                                  nights,
                                  total_price,
                                  checkin_date,
                                  checkin_time,
                                  checkout_date,
                                  checkout_time,
                                  payment_method,
                                  receipt_code,
                                  booking_date
                           FROM bookings
                           WHERE status = %s
                           ORDER BY booking_date DESC
                           """, (status_name,))

            bookings = cursor.fetchall()

            if not bookings:
                QMessageBox.information(self, f"{status_name} Bookings",
                                        f"No bookings found with status: {status_name}")
                return

            # Create dialog to show bookings
            dialog = QDialog(self)
            dialog.setWindowTitle(f"{status_name} Bookings - Detailed View")
            dialog.setFixedSize(900, 600)

            layout = QVBoxLayout()

            # Title
            title = QLabel(f"📋 {status_name} Bookings - Total: {len(bookings)}")
            title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
            title.setStyleSheet("color: #2c3e50; padding: 10px;")
            layout.addWidget(title)

            # Create table
            table = QTableWidget()
            table.setColumnCount(10)
            table.setHorizontalHeaderLabels([
                "Guest", "Hotel", "Guests", "Nights", "Price",
                "Check-in Date", "Check-in Time", "Check-out Date", "Check-out Time", "Receipt Code"
            ])

            table.setRowCount(len(bookings))

            for row, booking in enumerate(bookings):
                for col, value in enumerate(booking[:10]):  # First 10 columns
                    item = QTableWidgetItem(str(value))
                    if col == 4:  # Price column
                        item.setText(f"₱{float(value):,.2f}")
                    elif col in [5, 7]:  # Date columns
                        if value:
                            item.setText(value.strftime("%Y-%m-%d"))
                    elif col in [6, 8]:  # Time columns
                        if value:
                            item.setText(value.strftime("%I:%M %p"))
                    table.setItem(row, col, item)

            # Set column widths
            header = table.horizontalHeader()
            for i in range(10):
                if i in [0, 1]:  # Guest and Hotel names
                    header.setSectionResizeMode(i, QHeaderView.ResizeMode.Stretch)
                else:
                    header.setSectionResizeMode(i, QHeaderView.ResizeMode.ResizeToContents)

            layout.addWidget(table)

            # Close button
            close_btn = QPushButton("Close")
            close_btn.setStyleSheet("""
                QPushButton {
                    background-color: #6c757d;
                    color: white;
                    padding: 10px 20px;
                    font-weight: bold;
                    border-radius: 5px;
                    border: none;
                }
                QPushButton:hover {
                    background-color: #5a6268;
                }
            """)
            close_btn.clicked.connect(dialog.accept)
            layout.addWidget(close_btn)

            dialog.setLayout(layout)
            dialog.exec()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load {status_name} bookings: {str(e)}")

    def load_data(self):
        try:
            # Get status counts
            for status in self.status_data:
                cursor.execute("SELECT COUNT(*) FROM bookings WHERE status = %s", (status["name"],))
                count = cursor.fetchone()[0]
                status["count"] = count

            # Update status boxes
            for i, status in enumerate(self.status_data):
                self.status_widgets[i].layout().itemAt(1).widget().setText(str(status["count"]))

            # Get total statistics
            cursor.execute("SELECT COUNT(*), SUM(total_price) FROM bookings")
            total_bookings, total_revenue = cursor.fetchone()
            total_revenue = total_revenue or 0

            avg_booking = total_revenue / total_bookings if total_bookings > 0 else 0

            self.total_revenue_label.setText(f"Total Revenue: ₱{total_revenue:,.2f}")
            self.total_bookings_label.setText(f"Total Bookings: {total_bookings}")
            self.avg_booking_label.setText(f"Average Booking: ₱{avg_booking:,.2f}")

            # Update pie chart
            self.update_pie_chart()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load data: {str(e)}")

    def update_pie_chart(self):
        self.figure.clear()
        ax = self.figure.add_subplot(111)

        labels = [status["name"] for status in self.status_data]
        sizes = [status["count"] for status in self.status_data]
        colors = [status["color"] for status in self.status_data]

        # Only show labels for non-zero values
        filtered_labels = []
        filtered_sizes = []
        filtered_colors = []

        for i, size in enumerate(sizes):
            if size > 0:
                filtered_labels.append(labels[i])
                filtered_sizes.append(size)
                filtered_colors.append(colors[i])

        if filtered_sizes:
            ax.pie(filtered_sizes, labels=filtered_labels, colors=filtered_colors, autopct='%1.1f%%', startangle=90)
            ax.axis('equal')

        self.canvas.draw()


# Updated Admin Window - Fixed table sizing and removed status issues
class AdminWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Admin Panel - Davao Hotels")
        self.setFixedSize(1200, 800)  # Increased size for better table display

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        central_widget.setStyleSheet("""
            QWidget {
                background-color: #f8f9fa;
                font-family: Arial;
            }
        """)

        layout = QVBoxLayout()

        header = QLabel("👑 Davao Hotels Admin Dashboard")
        header.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        header.setStyleSheet(
            "color: #0078D7; padding: 20px; background-color: white; border-radius: 10px; margin: 10px;")
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(header)

        # Add shortcut for analytical dashboard
        self.analytical_shortcut = QShortcut(QKeySequence("Ctrl+Shift+A"), self)
        self.analytical_shortcut.activated.connect(self.open_analytical_dashboard)

        shortcut_info = QLabel("💡 Press Ctrl+Shift+A to open Analytical Dashboard")
        shortcut_info.setStyleSheet(
            "color: #6c757d; font-style: italic; padding: 10px; background-color: white; border-radius: 5px; margin: 5px;")
        shortcut_info.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(shortcut_info)

        # Bookings management
        bookings_label = QLabel("📋 Bookings Management")
        bookings_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        bookings_label.setStyleSheet(
            "color: #2c3e50; padding: 10px; background-color: white; border-radius: 5px; margin: 5px;")
        layout.addWidget(bookings_label)

        # Bookings table with better column sizing
        self.bookings_table = QTableWidget()
        self.bookings_table.setColumnCount(6)
        self.bookings_table.setHorizontalHeaderLabels(["Guest", "Hotel", "Nights", "Price", "Status", "Actions"])

        # Set column width policies
        header = self.bookings_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)  # Guest - stretch
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)  # Hotel - stretch
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)  # Nights - fit content
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)  # Price - fit content
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)  # Status - fit content
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)  # Actions - fit content

        self.bookings_table.setStyleSheet("""
            QTableWidget {
                background-color: white;
                border: 1px solid #ddd;
                border-radius: 5px;
                margin: 5px;
            }
            QHeaderView::section {
                background-color: #0078D7;
                color: white;
                padding: 8px;
                font-weight: bold;
            }
            QTableWidget::item {
                padding: 5px;
            }
        """)
        layout.addWidget(self.bookings_table)

        # Control buttons
        btn_layout = QHBoxLayout()

        refresh_btn = QPushButton("🔄 Refresh")
        refresh_btn.setStyleSheet("""
            QPushButton {
                background-color: #17a2b8;
                color: white;
                padding: 10px 20px;
                font-weight: bold;
                border-radius: 5px;
                border: none;
                margin: 5px;
            }
            QPushButton:hover {
                background-color: #138496;
            }
        """)
        refresh_btn.clicked.connect(self.load_bookings)

        analytical_btn = QPushButton("📊 Analytical Dashboard")
        analytical_btn.setStyleSheet("""
            QPushButton {
                background-color: #6f42c1;
                color: white;
                padding: 10px 20px;
                font-weight: bold;
                border-radius: 5px;
                border: none;
                margin: 5px;
            }
            QPushButton:hover {
                background-color: #5a32a3;
            }
        """)
        analytical_btn.clicked.connect(self.open_analytical_dashboard)

        btn_layout.addWidget(refresh_btn)
        btn_layout.addWidget(analytical_btn)
        btn_layout.addStretch()

        layout.addLayout(btn_layout)

        central_widget.setLayout(layout)
        self.load_bookings()

    def load_bookings(self):
        try:
            cursor.execute("""
                           SELECT id, guest_name, hotel_name, nights, total_price, status, receipt_code
                           FROM bookings
                           ORDER BY id DESC
                           """)
            bookings = cursor.fetchall()

            self.bookings_table.setRowCount(len(bookings))

            for row, booking in enumerate(bookings):
                # Skip ID column (booking[0]), start from guest_name (booking[1])
                for col, value in enumerate(booking[1:6]):  # Columns 1-5: guest_name to status
                    item = QTableWidgetItem(str(value))
                    if col == 3:  # Price column
                        item.setText(f"₱{float(value):,.2f}")
                    self.bookings_table.setItem(row, col, item)

                # Action buttons
                action_widget = QWidget()
                action_layout = QHBoxLayout()
                action_layout.setContentsMargins(2, 2, 2, 2)
                action_layout.setSpacing(2)

                status_combo = QComboBox()
                status_combo.addItems(
                    ["Pending", "Done Payment", "Checked-In", "Checked-Out", "Cancelled", "No-Show", "Refunded"])
                status_combo.setCurrentText(booking[5])
                status_combo.setStyleSheet("padding: 3px; border: 1px solid #ddd; border-radius: 3px; font-size: 10px;")
                status_combo.currentTextChanged.connect(lambda text, bid=booking[0]: self.update_status(bid, text))
                action_layout.addWidget(status_combo)

                receipt_btn = QPushButton("📄")
                receipt_btn.setStyleSheet("""
                    QPushButton {
                        background-color: #28a745;
                        color: white;
                        padding: 3px 6px;
                        border-radius: 3px;
                        border: none;
                        font-size: 10px;
                    }
                    QPushButton:hover {
                        background-color: #218838;
                    }
                """)
                receipt_btn.setToolTip("View Receipt")
                receipt_btn.clicked.connect(lambda checked, bid=booking[0]: self.show_receipt(bid))
                action_layout.addWidget(receipt_btn)

                # Remove button
                remove_btn = QPushButton("🗑️")
                remove_btn.setStyleSheet("""
                    QPushButton {
                        background-color: #dc3545;
                        color: white;
                        padding: 3px 6px;
                        border-radius: 3px;
                        border: none;
                        font-size: 10px;
                    }
                    QPushButton:hover {
                        background-color: #c82333;
                    }
                """)
                remove_btn.setToolTip("Remove Booking")
                remove_btn.clicked.connect(lambda checked, bid=booking[0]: self.remove_booking(bid))
                action_layout.addWidget(remove_btn)

                action_widget.setLayout(action_layout)
                self.bookings_table.setCellWidget(row, 5, action_widget)

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load bookings: {str(e)}")

    def remove_booking(self, booking_id):
        reply = QMessageBox.question(self, "Confirm Removal",
                                     "Are you sure you want to remove this booking?",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)

        if reply == QMessageBox.StandardButton.Yes:
            try:
                cursor.execute("DELETE FROM bookings WHERE id = %s", (booking_id,))
                conn.commit()
                QMessageBox.information(self, "Success", "Booking removed successfully!")
                self.load_bookings()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to remove booking: {str(e)}")

    def update_status(self, booking_id, new_status):
        try:
            cursor.execute("UPDATE bookings SET status = %s WHERE id = %s", (new_status, booking_id))
            conn.commit()
            QMessageBox.information(self, "Success", f"Booking status updated to {new_status}")
            self.load_bookings()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to update status: {str(e)}")

    def show_receipt(self, booking_id):
        try:
            cursor.execute("SELECT * FROM bookings WHERE id = %s", (booking_id,))
            booking_data = cursor.fetchone()

            if booking_data:
                # Get column count to handle different table structures
                cursor.execute("DESCRIBE bookings")
                columns = [column[0] for column in cursor.fetchall()]

                booking_dict = {
                    'id': booking_data[0],
                    'username': booking_data[1],
                    'guest_name': booking_data[2],
                    'hotel_name': booking_data[3],
                    'guests': booking_data[4],
                    'nights': booking_data[5],
                    'checkin_date': booking_data[6].strftime("%Y-%m-%d") if booking_data[6] else "N/A",
                    'checkin_time': booking_data[7].strftime("%I:%M %p") if booking_data[7] else "N/A",
                    'checkout_date': booking_data[8].strftime("%Y-%m-%d") if booking_data[8] else "N/A",
                    'checkout_time': booking_data[9].strftime("%I:%M %p") if booking_data[9] else "N/A",
                    'payment_method': booking_data[10],
                    'total_price': booking_data[11],
                    'status': booking_data[13] if len(booking_data) > 13 else "Pending",
                    'receipt_code': booking_data[14] if len(booking_data) > 14 else "N/A",
                    'services': booking_data[15] if len(booking_data) > 15 else ""
                }

                receipt_dialog = ReceiptDialog(self, booking_dict)
                receipt_dialog.exec()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load receipt: {str(e)}")

    def open_analytical_dashboard(self):
        self.analytical_dashboard = AnalyticalDashboard(self)
        self.analytical_dashboard.show()


# Updated Main Window - Remove city selection, only show Davao hotels
class MainWindow(QMainWindow):
    def __init__(self, username):
        super().__init__()
        self.username = username

        self.setWindowTitle("Davao Hotels Reservation System")
        self.setFixedSize(500, 500)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        central_widget.setStyleSheet("""
            QWidget {
                background-color: #f0f6ff;
                font-family: Arial;
            }
        """)

        # Header
        header_layout = QVBoxLayout()

        logo_label = QLabel("🏨")
        logo_label.setFont(QFont("Arial", 48))
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(logo_label)

        title = QLabel("Davao Hotels Reservation")
        title.setFont(QFont("Georgia", 20, QFont.Weight.Bold))
        title.setStyleSheet("color: #b68c2c;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(title)

        welcome = QLabel(f"Welcome, {username}!")
        welcome.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        welcome.setStyleSheet("color: #0078D7;")
        welcome.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(welcome)

        main_layout.addLayout(header_layout)

        # Content
        content_frame = QFrame()
        content_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 2px solid #ddd;
                border-radius: 10px;
                padding: 20px;
            }
        """)
        content_layout = QVBoxLayout()
        content_layout.setContentsMargins(30, 20, 30, 20)

        instruction = QLabel("Discover 10 Premium Hotels in Davao City")
        instruction.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        instruction.setStyleSheet("color: #2c3e50;")
        instruction.setAlignment(Qt.AlignmentFlag.AlignCenter)
        content_layout.addWidget(instruction)

        browse_btn = QPushButton("🏨 Browse Davao Hotels")
        browse_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078D7;
                color: white;
                padding: 15px;
                font-weight: bold;
                border-radius: 5px;
                font-size: 14px;
                border: none;
                margin: 10px 0px;
            }
            QPushButton:hover {
                background-color: #005a9e;
            }
        """)
        browse_btn.clicked.connect(self.show_hotels)
        content_layout.addWidget(browse_btn)

        check_receipt_btn = QPushButton("🔍 Check My Receipt")
        check_receipt_btn.setStyleSheet("""
            QPushButton {
                background-color: #28a745;
                color: white;
                padding: 15px;
                font-weight: bold;
                border-radius: 5px;
                font-size: 14px;
                border: none;
                margin: 10px 0px;
            }
            QPushButton:hover {
                background-color: #218838;
            }
        """)
        check_receipt_btn.clicked.connect(self.check_receipt)
        content_layout.addWidget(check_receipt_btn)

        content_frame.setLayout(content_layout)
        main_layout.addWidget(content_frame)

        # Footer
        footer = QLabel("© 2025 Davao Hotels Reservation System")
        footer.setFont(QFont("Arial", 9))
        footer.setStyleSheet("color: gray; padding: 10px;")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(footer)

        central_widget.setLayout(main_layout)

    def show_hotels(self):
        hotels_dialog = SimpleHotelsDialog(self, self.username)
        hotels_dialog.exec()

    def check_receipt(self):
        receipt_dialog = CheckReceiptDialog(self, self.username)
        receipt_dialog.exec()


# Login Window with Admin Shortcut - FIXED Ctrl+Alt+A shortcut
class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Davao Hotels Reservation Login")
        self.setFixedSize(400, 500)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        central_widget.setStyleSheet("""
            QWidget {
                background-color: white;
                font-family: Arial;
            }
        """)

        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)

        # Logo
        logo = QLabel("🏨")
        logo.setFont(QFont("Arial", 60))
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(logo)

        title = QLabel("Davao Hotels Reservation")
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        title.setStyleSheet("color: #0078D7;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        # Admin shortcut info - CHANGED TO Ctrl+Alt+A
        admin_shortcut_info = QLabel("💡 Press Ctrl+Alt+A for Admin Login")
        admin_shortcut_info.setStyleSheet(
            "color: #6c757d; font-size: 10px; font-style: italic; padding: 5px; background-color: #f8f9fa; border-radius: 3px;")
        admin_shortcut_info.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(admin_shortcut_info)

        # Login form
        layout.addWidget(QLabel("Username:"))
        self.username_entry = QLineEdit()
        self.username_entry.setStyleSheet("padding: 8px; border: 1px solid #ddd; border-radius: 3px;")
        layout.addWidget(self.username_entry)

        layout.addWidget(QLabel("Password:"))
        self.password_entry = QLineEdit()
        self.password_entry.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_entry.setStyleSheet("padding: 8px; border: 1px solid #ddd; border-radius: 3px;")
        layout.addWidget(self.password_entry)

        login_btn = QPushButton("Login")
        login_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078D7;
                color: white;
                padding: 12px;
                font-weight: bold;
                border-radius: 5px;
                border: none;
                margin: 10px 0px;
            }
            QPushButton:hover {
                background-color: #005a9e;
            }
        """)
        login_btn.clicked.connect(self.login)
        layout.addWidget(login_btn)

        # Simple registration
        reg_btn = QPushButton("Create New Account")
        reg_btn.setStyleSheet("background-color: transparent; color: #0078D7; border: none; padding: 5px;")
        reg_btn.clicked.connect(self.create_account)
        layout.addWidget(reg_btn)

        # Add admin shortcut - CHANGED TO Ctrl+Alt+A
        self.admin_shortcut = QShortcut(QKeySequence("Ctrl+Alt+A"), self)
        self.admin_shortcut.activated.connect(self.open_admin_login)

        central_widget.setLayout(layout)

    def open_admin_login(self):
        """Open admin login directly"""
        self.username_entry.setText("Gerude")
        self.password_entry.setText("123qwe")
        self.login()

    def login(self):
        username = self.username_entry.text().strip()
        password = self.password_entry.text().strip()

        if not username or not password:
            QMessageBox.warning(self, "Error", "Please enter both username and password.")
            return

        try:
            # Check admin
            cursor.execute("SELECT * FROM admins WHERE username=%s AND password=%s", (username, password))
            admin = cursor.fetchone()
            if admin:
                self.admin_window = AdminWindow()
                self.admin_window.show()
                self.hide()
                return

            # Check regular user
            cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
            if cursor.fetchone():
                QMessageBox.information(self, "Success", f"Welcome, {username}!")
                self.main_window = MainWindow(username)
                self.main_window.show()
                self.hide()
            else:
                QMessageBox.warning(self, "Error", "Invalid username or password.")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Database error: {str(e)}")

    def create_account(self):
        username, ok = QLineEdit.getText(self, "Create Account", "Enter username:")
        if not ok or not username:
            return

        password, ok = QLineEdit.getText(self, "Create Account", "Enter password:", QLineEdit.EchoMode.Password)
        if not ok or not password:
            return

        try:
            cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
            conn.commit()
            QMessageBox.information(self, "Success", "Account created successfully!")
        except mysql.connector.IntegrityError:
            QMessageBox.warning(self, "Error", "Username already exists.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to create account: {str(e)}")


# Main Application
if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Set application style
    app.setStyle("Fusion")

    window = LoginWindow()
    window.show()

    try:
        sys.exit(app.exec())
    except Exception as e:
        print(f"Application error: {e}")