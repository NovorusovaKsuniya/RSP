
class Customer:
    def __init__(self, cid, fam, im, otc, adr, card, acc):
        self.cid = cid
        self.fam = fam
        self.im = im
        self.otc = otc
        self.adr = adr
        self.card = str(card)
        self.acc = str(acc)

    # геттеры и сеттеры 
    def get_id(self): return self.cid
    def set_id(self, x): self.cid = x

    def get_fam(self): return self.fam
    def set_fam(self, x): self.fam = x

    def get_im(self): return self.im
    def set_im(self, x): self.im = x

    def get_otc(self): return self.otc
    def set_otc(self, x): self.otc = x

    def get_adr(self): return self.adr
    def set_adr(self, x): self.adr = x

    def get_card(self): return self.card
    def set_card(self, x): self.card = str(x)

    def get_acc(self): return self.acc
    def set_acc(self, x): self.acc = str(x)

    
    def __str__(self):
        return f"[{self.cid}] {self.fam} {self.im} {self.otc}; Адрес: {self.adr}; Карта: {self.card}; Счёт: {self.acc}"


c = []
c.append(Customer(1, "Иванов",   "Пётр",   "Сергеевич", "г. Симферополь, ул. Ленина, 10", "4276380012345678", "40817810000000000123"))
c.append(Customer(2, "Петров",   "Илья",   "Игоревич",  "г. Москва, Тверская, 1",        "5469340011112222", "40817810000000000456"))
c.append(Customer(3, "Сидорова", "Анна",   "Олеговна",  "г. Казань, Баумана, 5",         "2200770099990001", "40817810000000000789"))
c.append(Customer(4, "Андреев",  "Виктор", "Павлович",  "г. СПб, Невский, 25",           "4276380099998888", "40817810000000000333"))
c.append(Customer(5, "Борисова", "Елена",  "Петровна",  "г. Омск, Ленина, 3",            "5469340090001000", "40817810000000000222"))

print("A) Список покупателей (алфавит):")
c_sorted = sorted(c, key=lambda x: (x.get_fam().lower(), x.get_im().lower(), x.get_otc().lower()))
for x in c_sorted:
    print(x)

def card_to_int(s):
    return int(str(s).replace(" ", ""))

print("\nB) Поиск по интервалу номеров карт:")
a = input("Введите нижнюю границу (например 2200770000000000): ").strip()
b = input("Введите верхнюю границу (например 5469340099999999): ").strip()

try:
    left = card_to_int(a)
    right = card_to_int(b)
    if left > right:
        left, right = right, left

    print(f"\nПокупатели с номером карты в интервале [{left}; {right}]:")
    found = False
    for x in c:
        num = card_to_int(x.get_card())
        if left <= num <= right:
            print(x)
            found = True
    if not found:
        print("Нет совпадений.")
except ValueError:
    print("Ошибка: границы интервала должны быть числами.")
