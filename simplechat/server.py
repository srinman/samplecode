#!/usr/bin/env python3
"""
Simple Socket Server
Listens for connections and displays messages from clients
"""

import socket
import threading
import time

class ChatServer:
    def __init__(self, host='localhost', port=12345):
        self.host = host
        self.port = port
        self.clients = []
        self.running = False
        
    def handle_client(self, client_socket, client_address):
        """Handle messages from a connected client"""
        print(f"[NEW CONNECTION] {client_address} connected.")
        
        try:
            while self.running:
                # Receive message from client
                message = client_socket.recv(1024).decode('utf-8')
                
                if not message:
                    break
                    
                print(f"[{client_address}] Received: {message}")
                
                # Send acknowledgment back to client
                response = f"Awesome. I got your message: '{message}'"
                client_socket.send(response.encode('utf-8'))
                
                # If client sends 'quit', close connection
                if message.lower() == 'quit':
                    print(f"[{client_address}] Client requested to quit.")
                    break
                    
        except ConnectionResetError:
            print(f"[{client_address}] Connection lost unexpectedly.")
        except Exception as e:
            print(f"[{client_address}] Error: {e}")
        finally:
            # Clean up connection
            client_socket.close()
            if client_socket in self.clients:
                self.clients.remove(client_socket)
            print(f"[{client_address}] Disconnected.")
    
    def start_server(self):
        """Start the server and listen for connections"""
        # Create socket
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        try:
            # Bind socket to address
            server_socket.bind((self.host, self.port))
            server_socket.listen(5)  # Allow up to 5 queued connections
            
            self.running = True
            print(f"[STARTING] Server is listening on {self.host}:{self.port}")
            print("[INFO] Waiting for connections...")
            print("[INFO] Press Ctrl+C to stop the server")
            
            while self.running:
                try:
                    # Accept new connection
                    client_socket, client_address = server_socket.accept()
                    self.clients.append(client_socket)
                    
                    # Create new thread to handle client
                    client_thread = threading.Thread(
                        target=self.handle_client,
                        args=(client_socket, client_address)
                    )
                    client_thread.daemon = True  # Thread will close when main program closes
                    client_thread.start()
                    
                except socket.error as e:
                    if self.running:
                        print(f"[ERROR] Socket error: {e}")
                        
        except KeyboardInterrupt:
            print("\n[SHUTDOWN] Server shutting down...")
        except Exception as e:
            print(f"[ERROR] Server error: {e}")
        finally:
            self.running = False
            # Close all client connections
            for client in self.clients:
                client.close()
            server_socket.close()
            print("[SHUTDOWN] Server stopped.")

if __name__ == "__main__":
    # Create and start server
    server = ChatServer()
    server.start_server()
