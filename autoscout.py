# Нова фішка діагностики
import tkinter as tk
from tkinter import messagebox
# AutoScout Diagnostic Engine v2.0
# =======================================================
# БЛОК ДЛЯ СКРІНШОТУ №2 (ПАТЕРН СТРАТЕГІЯ - STRATEGY)
# =======================================================
class ScanStrategy:
    def execute(self):
        pass

class QuickScanStrategy(ScanStrategy):
    def execute(self):
        return ["P0171 (Бідна суміш) - Тільки двигун"]

class DeepScanStrategy(ScanStrategy):
    def execute(self):
        return [
            "P0171 (Бідна суміш) - Двигун",
            "B1001 (Помилка Airbag) - Система безпеки",
            "U0100 (Втрата зв'язку з блоком ABS) - Електроніка",
            "⚠️ Виявлено розбіжність пробігу в блоках!"
        ]

# --- Моделі ---
class AutoScoutModel:
    def __init__(self):
        self.vin_code = ""
        self.dtc_codes = []

# --- Логіка (Intent) ---
class InspectionIntent:
    def __init__(self, model):
        self.model = model
        self.strategy = QuickScanStrategy() # Стратегія за замовчуванням

    def set_strategy(self, strategy: ScanStrategy):
        self.strategy = strategy

    def perform_scan(self):
        self.model.dtc_codes = self.strategy.execute()
        return self.model.dtc_codes

# =======================================================
# БЛОК ДЛЯ СКРІНШОТУ №1 (ПАТЕРН ОДИНАК - SINGLETON)
# =======================================================
class ServiceLocator:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ServiceLocator, cls).__new__(cls)
            cls._instance.model = AutoScoutModel()
            cls._instance.intent = InspectionIntent(cls._instance.model)
            print("ServiceLocator initialized successfully.")
        return cls._instance

# =======================================================
# БЛОК ДЛЯ СКРІНШОТУ №3 (ПАТЕРН ФАСАД - FACADE)
# =======================================================
class InspectionFacade:
    def __init__(self, locator):
        self.locator = locator

    def prepare_inspection(self, vin):
        print("--- Facade: System Boot Sequence Started ---")
        print(f"Validating VIN: {vin} in State Databases...")
        print("Connecting to OBD-II Adapter via Bluetooth...")
        print("System Ready for Scanning.")
        return True

# --- Інтерфейс (UI) ---
class AutoScoutApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AutoScout - Patterns")
        
        # Ініціалізація через Одинак та Фасад
        self.locator = ServiceLocator()
        self.facade = InspectionFacade(self.locator)
        self.intent = self.locator.intent
        
        # Виклик Фасаду при старті
        self.facade.prepare_inspection("WBA12345678901234")

        tk.Button(root, text="Швидка перевірка (Quick Scan)", 
                  command=self.run_quick, bg="#2ECC71", width=30, height=2).pack(pady=20)
                  
        tk.Button(root, text="Глибока діагностика (Deep Scan)", 
                  command=self.run_deep, bg="#E74C3C", fg="white", width=30, height=2).pack(pady=10)

    def run_quick(self):
        self.intent.set_strategy(QuickScanStrategy())
        results = self.intent.perform_scan()
        messagebox.showinfo("Результат Швидкого Сканування", "\n".join(results))

    def run_deep(self):
        self.intent.set_strategy(DeepScanStrategy())
        results = self.intent.perform_scan()
        messagebox.showerror("Результат Глибокої Діагностики", "\n".join(results))

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("350x250")
    app = AutoScoutApp(root)
    root.mainloop()