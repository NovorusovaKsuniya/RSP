
import time, argparse, threading

def run(mode: str, S: int, CAP: int, MEALS: int, SECS: float):
    cond = threading.Condition()
    
    portions = 0                 
    need_refill = True           
    stop_cook = False            # завершения повара
    ate_round = set()            # кто уже ел

    meals = [0]*S                # сколько съел каждый 

    def cook():
        nonlocal portions, need_refill, stop_cook, ate_round
        while True:
            with cond:
                while not (need_refill and portions == 0):
                    if stop_cook: return
                    cond.wait(timeout=0.1)
                    if stop_cook: return
                
                portions = CAP
                need_refill = False
                ate_round.clear()  
                cond.notify_all()
            time.sleep(0.002)   

    
    def savage(sid: int, meals_goal: int|None):
        nonlocal portions, need_refill, ate_round
        done = 0
        while meals_goal is None or done < meals_goal:
            with cond:
                
                while True:
                    if portions == 0:
                        need_refill = True
                        cond.notify_all()
                        cond.wait()
                        continue
                    if mode == "hungry" and sid in ate_round and len(ate_round) < min(CAP, S):
                        cond.wait()     
                        continue
                    break

                
                portions -= 1
                if mode == "hungry":
                    ate_round.add(sid)
                meals[sid] += 1
                done += 1
                cond.notify_all()
            time.sleep(0.001)          

    
    t0 = time.perf_counter_ns()
    cook_t = threading.Thread(target=cook, daemon=True); cook_t.start()

    threads = []
    for sid in range(S):
        goal = None if mode == "hungry" else MEALS
        th = threading.Thread(target=savage, args=(sid, goal), daemon=True)
        threads.append(th); th.start()

    if mode == "hungry":
        # работаём фиксированное время
        end = time.perf_counter() + SECS
        try:
            while time.perf_counter() < end:
                time.sleep(0.05)
        except KeyboardInterrupt:
            pass
        with cond:
            stop_cook = True
            cond.notify_all()
        cook_t.join(timeout=1.0)
    else:
        # ждём, пока все докушают
        for th in threads: th.join()
        with cond:
            stop_cook = True
            cond.notify_all()
        cook_t.join(timeout=1.0)

    t1 = time.perf_counter_ns()
    print(f"Mode={mode}, savages={S}, capacity={CAP}, meals_goal={MEALS if mode=='once' else '∞'}")
    print("Meals per savage:", meals)
    print(f"Time={(t1-t0)/1e9:.6f}s")

if __name__ == "__main__":
    ap = argparse.ArgumentParser("Savages (simple)")
    ap.add_argument("--mode", choices=["once","hungry"], default="once")
    ap.add_argument("--savages", type=int, default=5)
    ap.add_argument("--capacity", type=int, default=3)
    ap.add_argument("--meals", type=int, default=1)       # для once
    ap.add_argument("--seconds", type=float, default=3.0) # для hungry
    a = ap.parse_args()
    run(a.mode, a.savages, a.capacity, a.meals, a.seconds)
