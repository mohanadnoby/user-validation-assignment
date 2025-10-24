import re
from datetime import datetime

class UserValidation:
    @staticmethod
    def validate_email(email: str) -> bool:
        if not email or not isinstance(email, str):
            return False
        pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
        return re.match(pattern, email.strip()) is not None

    @staticmethod
    def validate_username(username: str) -> bool:
        if not username or not isinstance(username, str):
            return False
        pattern = r"^[A-Za-z0-9_]{3,20}$"
        return re.match(pattern, username) is not None

    @staticmethod
    def validate_phone_number(phone: str) -> bool:
        if not phone or not isinstance(phone, str):
            return False
        pattern = r"^(?:\+?20)?(10|11|12|15)\d{8}$"
        return re.match(pattern, phone) is not None

    @staticmethod
    def validate_national_id(national_id: str) -> bool:
        if not national_id or not isinstance(national_id, str) or not national_id.isdigit():
            return False
        if len(national_id) != 14:
            return False

        century = national_id[0]
        if century not in ['2', '3']:
            return False

        year = int(national_id[1:3])
        month = int(national_id[3:5])
        day = int(national_id[5:7])
        governorate = int(national_id[7:9])

        if month < 1 or month > 12:
            return False
        if day < 1 or day > 31:
            return False
        if governorate < 1 or governorate > 88:
            return False

        try:
            if century == '2':
                datetime.strptime(f"19{year:02d}-{month:02d}-{day:02d}", "%Y-%m-%d")
            else:
                datetime.strptime(f"20{year:02d}-{month:02d}-{day:02d}", "%Y-%m-%d")
        except ValueError:
            return False

        return True
