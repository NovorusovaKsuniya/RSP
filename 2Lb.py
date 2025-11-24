from abc import ABC, abstractmethod
from typing import List, Optional
import json

# Абстрактный базовый класс для всех тарифов
class Tariff(ABC):
    def __init__(self, name: str, monthly_fee: float, clients_count: int = 0):
        self._name = name
        self._monthly_fee = monthly_fee
        self._clients_count = clients_count
    
    @abstractmethod
    def get_description(self) -> str:
        pass
    
    def get_name(self) -> str:
        return self._name
    
    def get_monthly_fee(self) -> float:
        return self._monthly_fee
    
    def get_clients_count(self) -> int:
        return self._clients_count
    
    def add_client(self):
        self._clients_count += 1
    
    def remove_client(self):
        if self._clients_count > 0:
            self._clients_count -= 1
    
    def __str__(self) -> str:
        return f"{self._name} (Аб. плата: {self._monthly_fee} руб., Клиентов: {self._clients_count})"

# Базовый класс для мобильных тарифов
class MobileTariff(Tariff):
    def __init__(self, name: str, monthly_fee: float, minutes: int, internet_gb: int, sms: int, clients_count: int = 0):
        super().__init__(name, monthly_fee, clients_count)
        self._minutes = minutes
        self._internet_gb = internet_gb
        self._sms = sms
    
    def get_minutes(self) -> int:
        return self._minutes
    
    def get_internet_gb(self) -> int:
        return self._internet_gb
    
    def get_sms(self) -> int:
        return self._sms
    
    def get_description(self) -> str:
        return (f"{self._name}: {self._monthly_fee} руб/мес, "
                f"{self._minutes} мин, {self._internet_gb} ГБ, {self._sms} SMS")

# Конкретные типы тарифов
class BasicTariff(MobileTariff):
    def __init__(self, clients_count: int = 0):
        super().__init__("Базовый", 300, 200, 5, 50, clients_count)

class StandardTariff(MobileTariff):
    def __init__(self, clients_count: int = 0):
        super().__init__("Стандарт", 500, 500, 15, 100, clients_count)

class PremiumTariff(MobileTariff):
    def __init__(self, clients_count: int = 0):
        super().__init__("Премиум", 1000, 1000, 30, 200, clients_count)

class BusinessTariff(MobileTariff):
    def __init__(self, clients_count: int = 0):
        super().__init__("Бизнес", 1500, 2000, 50, 500, clients_count)

class UnlimitedTariff(MobileTariff):
    def __init__(self, clients_count: int = 0):
        super().__init__("Безлимитный", 2000, -1, -1, -1, clients_count)
    
    def get_description(self) -> str:
        return f"{self._name}: {self._monthly_fee} руб/мес, безлимитные звонки, интернет и SMS"

# Класс для управления тарифами компании
class MobileCompany:
    def __init__(self, name: str = "МобиКом"):
        self._name = name
        self._tariffs: List[Tariff] = []
        self._load_tariffs()
    
    def _load_tariffs(self):
        """Загрузка стандартных тарифов по умолчанию"""
        default_tariffs = [
            BasicTariff(50),
            StandardTariff(120),
            PremiumTariff(75),
            BusinessTariff(30),
            UnlimitedTariff(25)
        ]
        self._tariffs.extend(default_tariffs)
    
    def add_tariff(self, tariff: Tariff):
        self._tariffs.append(tariff)
    
    def get_tariffs(self) -> List[Tariff]:
        return self._tariffs.copy()
    
    def get_total_clients(self) -> int:
        return sum(tariff.get_clients_count() for tariff in self._tariffs)
    
    def sort_tariffs_by_fee(self, reverse: bool = False) -> List[Tariff]:
        """Сортировка тарифов по размеру абонентской платы"""
        return sorted(self._tariffs, key=lambda x: x.get_monthly_fee(), reverse=reverse)
    
    def find_tariffs_by_fee_range(self, min_fee: float, max_fee: float) -> List[Tariff]:
        """Поиск тарифов в заданном диапазоне абонентской платы"""
        return [tariff for tariff in self._tariffs 
                if min_fee <= tariff.get_monthly_fee() <= max_fee]
    
    def find_tariffs_by_parameters(self, min_minutes: int = 0, min_internet: int = 0, 
                                  min_sms: int = 0, max_fee: float = float('inf')) -> List[Tariff]:
        """Поиск тарифов по параметрам"""
        result = []
        for tariff in self._tariffs:
            if (isinstance(tariff, MobileTariff) and
                (tariff.get_minutes() >= min_minutes or tariff.get_minutes() == -1) and
                (tariff.get_internet_gb() >= min_internet or tariff.get_internet_gb() == -1) and
                (tariff.get_sms() >= min_sms or tariff.get_sms() == -1) and
                tariff.get_monthly_fee() <= max_fee):
                result.append(tariff)
        return result
    
    def save_to_file(self, filename: str = "tariffs.json"):
        """Сохранение тарифов в файл"""
        data = {
            "company_name": self._name,
            "tariffs": [
                {
                    "type": tariff.__class__.__name__,
                    "clients_count": tariff.get_clients_count()
                }
                for tariff in self._tariffs
            ]
        }
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def load_from_file(self, filename: str = "tariffs.json"):
        """Загрузка тарифов из файла"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self._name = data.get("company_name", self._name)
            self._tariffs.clear()
            
            for tariff_data in data.get("tariffs", []):
                tariff_type = tariff_data.get("type")
                clients_count = tariff_data.get("clients_count", 0)
                
                if tariff_type == "BasicTariff":
                    self._tariffs.append(BasicTariff(clients_count))
                elif tariff_type == "StandardTariff":
                    self._tariffs.append(StandardTariff(clients_count))
                elif tariff_type == "PremiumTariff":
                    self._tariffs.append(PremiumTariff(clients_count))
                elif tariff_type == "BusinessTariff":
                    self._tariffs.append(BusinessTariff(clients_count))
                elif tariff_type == "UnlimitedTariff":
                    self._tariffs.append(UnlimitedTariff(clients_count))
            
            print(f"Данные загружены из файла {filename}")
            
        except FileNotFoundError:
            print("Файл не найден, используются стандартные тарифы")
        except json.JSONDecodeError:
            print("Ошибка чтения файла, используются стандартные тарифы")

# Главное меню приложения
class MobileCompanyApp:
    def __init__(self):
        self.company = MobileCompany()
    
    def display_menu(self):
        print("\n" + "="*50)
        print("МОБИЛЬНАЯ КОМПАНИЯ - СИСТЕМА УПРАВЛЕНИЯ ТАРИФАМИ")
        print("="*50)
        print("1. Показать все тарифы")
        print("2. Общее количество клиентов")
        print("3. Сортировать тарифы по абонентской плате")
        print("4. Найти тарифы по диапазону цены")
        print("5. Найти тарифы по параметрам")
        print("6. Сохранить данные в файл")
        print("7. Загрузить данные из файла")
        print("0. Выход")
        print("="*50)
    
    def show_all_tariffs(self):
        print("\n--- ВСЕ ТАРИФЫ КОМПАНИИ ---")
        for i, tariff in enumerate(self.company.get_tariffs(), 1):
            print(f"{i}. {tariff.get_description()}")
    
    def show_total_clients(self):
        total = self.company.get_total_clients()
        print(f"\nОбщее количество клиентов: {total}")
    
    def sort_tariffs(self):
        sorted_tariffs = self.company.sort_tariffs_by_fee()
        print("\n--- ТАРИФЫ ОТСОРТИРОВАНЫ ПО АБОНЕНТСКОЙ ПЛАТЕ ---")
        for i, tariff in enumerate(sorted_tariffs, 1):
            print(f"{i}. {tariff}")
    
    def find_by_price_range(self):
        try:
            min_price = float(input("Минимальная цена: "))
            max_price = float(input("Максимальная цена: "))
            
            found_tariffs = self.company.find_tariffs_by_fee_range(min_price, max_price)
            print(f"\n--- ТАРИФЫ В ДИАПАЗОНЕ {min_price}-{max_price} руб. ---")
            
            if found_tariffs:
                for i, tariff in enumerate(found_tariffs, 1):
                    print(f"{i}. {tariff}")
            else:
                print("Тарифы не найдены")
                
        except ValueError:
            print("Ошибка: введите числовые значения")
    
    def find_by_parameters(self):
        try:
            print("\nВведите параметры поиска (0 - если параметр не важен):")
            min_minutes = int(input("Минимальное количество минут: "))
            min_internet = int(input("Минимальный интернет (ГБ): "))
            min_sms = int(input("Минимальное количество SMS: "))
            max_fee = float(input("Максимальная абонентская плата: "))
            
            found_tariffs = self.company.find_tariffs_by_parameters(
                min_minutes, min_internet, min_sms, max_fee
            )
            
            print(f"\n--- НАЙДЕННЫЕ ТАРИФЫ ---")
            if found_tariffs:
                for i, tariff in enumerate(found_tariffs, 1):
                    print(f"{i}. {tariff.get_description()}")
            else:
                print("Тарифы не найдены")
                
        except ValueError:
            print("Ошибка: введите числовые значения")
    
    def run(self):
        while True:
            self.display_menu()
            choice = input("Выберите действие: ")
            
            if choice == "1":
                self.show_all_tariffs()
            elif choice == "2":
                self.show_total_clients()
            elif choice == "3":
                self.sort_tariffs()
            elif choice == "4":
                self.find_by_price_range()
            elif choice == "5":
                self.find_by_parameters()
            elif choice == "6":
                self.company.save_to_file()
                print("Данные сохранены в файл tariffs.json")
            elif choice == "7":
                self.company.load_from_file()
            elif choice == "0":
                print("Выход из программы...")
                break
            else:
                print("Неверный выбор. Попробуйте снова.")
            
            input("\nНажмите Enter для продолжения...")

# Запуск программы5
if __name__ == "__main__":
    app = MobileCompanyApp()
    app.run()