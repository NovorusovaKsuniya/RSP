import threading
import time
import random
from collections import deque

class FairPot:
    def __init__(self, capacity, num_savages):
        self.capacity = capacity
        self.portions = 0
        self.num_savages = num_savages
        self.lock = threading.Lock()
        self.empty = threading.Condition(self.lock)
        self.full = threading.Condition(self.lock)
        
        self.hungry_savages = deque()
        self.current_eater = None
    
    def take_portions(self, savage_id):
        with self.lock:
            if savage_id not in self.hungry_savages:
                self.hungry_savages.append(savage_id)
            
            while (self.portions == 0 or 
                   self.hungry_savages[0] != savage_id or 
                   self.current_eater is not None):
                
                if self.portions == 0:
                    print(f"Дикарь {savage_id} ждет - кастрюля пуста")
                    self.empty.notify()  # Будим повара
                
                if self.hungry_savages[0] != savage_id:
                    print(f"Дикарь {savage_id} ждет своей очереди")
                
                if self.current_eater is not None:
                    print(f"Дикарь {savage_id} ждет - дикарь {self.current_eater} ест")
                
                self.full.wait()
            
            self.current_eater = savage_id
            self.hungry_savages.popleft()
            self.portions -= 1
            
            print(f"Дикарь {savage_id} взял порцию. Осталось: {self.portions}/{self.capacity}")
            
            if self.portions == 0:
                self.empty.notify()
            
            self.current_eater = None
            
            if self.hungry_savages:
                self.full.notify() 
            else:
                self.full.notify_all()  
    
    def fill_pot(self, cook_id):
        with self.lock:
            while self.portions > 0:
                print(f"Повар {cook_id} ждет - кастрюля еще не пуста")
                self.empty.wait()
            
            self.portions = self.capacity
            print(f"Повар {cook_id} наполнил кастрюлю. Порций: {self.portions}/{self.capacity}")
            
            self.full.notify_all()

def continuous_savage(savage_id, pot, simulation_time):
    start_time = time.time()
    meals_eaten = 0
    
    while time.time() - start_time < simulation_time:
        time.sleep(random.uniform(0.3, 0.8))
        
        pot.take_portions(savage_id)
        meals_eaten += 1
        
        time.sleep(random.uniform(0.2, 0.5))
    
    print(f"Дикарь {savage_id} съел {meals_eaten} порций")

def continuous_cook(cook_id, pot, simulation_time):

    start_time = time.time()
    fills_done = 0
    
    while time.time() - start_time < simulation_time:
        pot.fill_pot(cook_id)
        fills_done += 1
        
        time.sleep(random.uniform(0.5, 1.0))
    
    print(f"Повар {cook_id} наполнил кастрюлю {fills_done} раз")

def lab3_savages2():

    print("=== Lab3.2 ===")
    
  
    POT_CAPACITY = 5          
    NUM_SAVAGES = 8           
    SIMULATION_TIME = 5     
    
    pot = FairPot(POT_CAPACITY, NUM_SAVAGES)
    
    print(f"Кастрюля вмещает {POT_CAPACITY} порций")
    print(f"Дикарей: {NUM_SAVAGES}")
    print(f"Время симуляции: {SIMULATION_TIME} секунд")
    print("Запуск симуляции...\n")
    
    # Создаем потоки дикарей
    savage_threads = []
    for i in range(NUM_SAVAGES):
        thread = threading.Thread(
            target=continuous_savage, 
            args=(i, pot, SIMULATION_TIME),
            name=f"Savage-{i}"
        )
        savage_threads.append(thread)
    
    
    cook_thread = threading.Thread(
        target=continuous_cook,
        args=(1, pot, SIMULATION_TIME),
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
    lab3_savages2()