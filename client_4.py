import socket
import struct
import threading
import time

class MulticastClient:
    def __init__(self, multicast_group='233.0.0.1', port=1502):
        self.multicast_group = multicast_group
        self.port = port
        self.socket = None
        self.running = False
        
    def start_client(self):
      
        try:

            self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            
            self.socket.bind(('', self.port))
            

            group = socket.inet_aton(self.multicast_group)
            mreq = struct.pack('4sL', group, socket.INADDR_ANY)
            self.socket.setsockopt(
                socket.IPPROTO_IP, 
                socket.IP_ADD_MEMBERSHIP, 
                mreq
            )
            
            self.running = True
            print(f"Клиент запущен. Ожидание сообщений от сервера...")
            print(f"Multicast группа: {self.multicast_group}:{self.port}")
            print("Нажмите Ctrl+C для выхода\n")
            print("-" * 50)
            
            receive_thread = threading.Thread(target=self.receive_messages)
            receive_thread.daemon = True
            receive_thread.start()
            
            while self.running:
                time.sleep(1)
                
        except Exception as e:
            print(f"Ошибка при запуске клиента: {e}")
        finally:
            self.stop_client()
    
    def receive_messages(self):
        while self.running:
            try:
                data, address = self.socket.recvfrom(1024)
                message = data.decode('utf-8')
                print(f"\n[Сервер {address[0]}:{address[1]}] {message}")
                print("> ", end="", flush=True)
                
            except socket.error as e:
                if self.running:
                    print(f"Ошибка при приеме сообщения: {e}")
                break
            except Exception as e:
                if self.running:
                    print(f"Неожиданная ошибка: {e}")
                break
    
    def stop_client(self):
        self.running = False
        if self.socket:
            try:
                group = socket.inet_aton(self.multicast_group)
                mreq = struct.pack('4sL', group, socket.INADDR_ANY)
                self.socket.setsockopt(
                    socket.IPPROTO_IP, 
                    socket.IP_DROP_MEMBERSHIP, 
                    mreq
                )
            except:
                pass
            self.socket.close()
        print("\nКлиент остановлен.")

def main():
    client = MulticastClient()
    
    try:
        client.start_client()
    except KeyboardInterrupt:
        print("\nЗавершение работы клиента...")
        client.stop_client()

if __name__ == "__main__":
    main()