import threading
import time
import random

class Pot:
    def __init__(self, capacity):
        self.capacity = capacity
        self.portions = 0
        self.lock = threading.Lock()
        self.empty = threading.Condition(self.lock)
        self.full = threading.Condition(self.lock)
    
    def take_portions(self, savage_id):
        with self.lock:
            while self.portions == 0:
                print(f"Дикарь {savage_id} ждет - кастрюля пуста")
                self.empty.notify() 
                self.full.wait()     
            
            
            self.portions -= 1
            print(f"Дикарь {savage_id} взял порцию. Осталось: {self.portions}/{self.capacity}")
            
            if self.portions == 0:
                self.empty.notify()
    
    def fill_pot(self, cook_id):
        with self.lock:
            while self.portions > 0:
                print(f"Повар {cook_id} ждет - кастрюля еще не пуста")
                self.empty.wait()
            
            self.portions = self.capacity
            print(f"Повар {cook_id} наполнил кастрюлю. Порций: {self.portions}/{self.capacity}")
            
            self.full.notify_all()

def savage(savage_id, pot, meals_to_eat):
    for meal in range(meals_to_eat):
        time.sleep(random.uniform(1, 5))
        pot.take_portions(savage_id)
        time.sleep(random.uniform(1, 3))

def cook(cook_id, pot, cooking_sessions):
    for session in range(cooking_sessions):
        pot.fill_pot(cook_id)
        time.sleep(random.uniform(2, 4))

def lab3_savages1():
    
    print("=== Lab3.1")
    
    
    POT_CAPACITY = 5          
    NUM_SAVAGES = 8           
    MEALS_PER_SAVAGE = 1      
    COOKING_SESSIONS = 2      
    
    pot = Pot(POT_CAPACITY)
    
    print(f"Кастрюля вмещает {POT_CAPACITY} порций")
    print(f"Дикарей: {NUM_SAVAGES}, каждый съест {MEALS_PER_SAVAGE} порцию")
    print("Запуск симуляции...\n")
    
    
    savage_threads = []
    for i in range(NUM_SAVAGES):
        thread = threading.Thread(
            target=savage, 
            args=(i, pot, MEALS_PER_SAVAGE),
            name=f"Savage-{i}"
        )
        savage_threads.append(thread)
    
    cook_thread = threading.Thread(
        target=cook,
        args=(1, pot, COOKING_SESSIONS),
        name="Cook"
    )
    
    cook_thread.start()
    for thread in savage_threads:
        thread.start()
    
   
    for thread in savage_threads:
        thread.join()
    cook_thread.join()
    
    print("\nСимуляция завершена!")

if __name__ == "__main__":
    lab3_savages1()