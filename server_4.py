import socket
import struct
import threading
import time

class MulticastServer:
    def __init__(self, multicast_group='233.0.0.1', port=1502):
        self.multicast_group = multicast_group
        self.port = port
        self.socket = None
        self.running = False
        
    def start_server(self):
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            
            ttl = struct.pack('b', 1)
            self.socket.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, ttl)
            
            self.running = True
            print(f"Сервер запущен. Multicast группа: {self.multicast_group}:{self.port}")
            print("Введите сообщения для отправки клиентам (или 'quit' для выхода):")
            
            send_thread = threading.Thread(target=self.send_messages)
            send_thread.daemon = True
            send_thread.start()
            
            send_thread.join()
            
        except Exception as e:
            print(f"Ошибка при запуске сервера: {e}")
        finally:
            self.stop_server()
    
    def send_messages(self):
        while self.running:
            try:
                message = input().strip()
                
                if message.lower() == 'quit':
                    self.running = False
                    break
                
                if message:
                    self.socket.sendto(
                        message.encode('utf-8'),
                        (self.multicast_group, self.port)
                    )
                    print(f"Сообщение отправлено: {message}")
                    
            except KeyboardInterrupt:
                self.running = False
                break
            except Exception as e:
                print(f"Ошибка при отправке сообщения: {e}")
    
    def stop_server(self):
        self.running = False
        if self.socket:
            self.socket.close()
        print("Сервер остановлен.")

def main():
    server = MulticastServer()
    server.start_server()

if __name__ == "__main__":
    main()