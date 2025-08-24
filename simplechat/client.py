#!/usr/bin/env python3
"""
Simple Socket Client
Connects to server and sends messages in a chat-like interface
"""

import socket
import sys

class ChatClient:
    def __init__(self, host='localhost', port=12345):
        self.host = host
        self.port = port
        self.client_socket = None
        
    def connect_to_server(self):
        """Connect to the server"""
        try:
            self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.client_socket.connect((self.host, self.port))
            print(f"[CONNECTED] Successfully connected to {self.host}:{self.port}")
            return True
        except ConnectionRefusedError:
            print(f"[ERROR] Could not connect to server at {self.host}:{self.port}")
            print("[ERROR] Make sure the server is running first!")
            return False
        except Exception as e:
            print(f"[ERROR] Connection failed: {e}")
            return False
    
    def send_message(self, message):
        """Send a message to the server and receive response"""
        try:
            # Send message
            self.client_socket.send(message.encode('utf-8'))
            print(f"[SENT] {message}")
            
            # Receive response
            response = self.client_socket.recv(1024).decode('utf-8')
            print(f"[SERVER RESPONSE] {response}")
            
            return True
        except Exception as e:
            print(f"[ERROR] Failed to send message: {e}")
            return False
    
    def start_chat(self):
        """Start the chat interface"""
        if not self.connect_to_server():
            return
        
        print("\n" + "="*50)
        print("Welcome to Simple Chat Client!")
        print("Type your messages and press Enter to send")
        print("Type 'quit' to exit")
        print("="*50 + "\n")
        
        try:
            while True:
                # Get user input
                message = input("You: ").strip()
                
                if not message:
                    continue
                
                # Send message to server
                if not self.send_message(message):
                    break
                
                # If user types quit, exit
                if message.lower() == 'quit':
                    print("[INFO] Disconnecting from server...")
                    break
                
                print()  # Add empty line for readability
                
        except KeyboardInterrupt:
            print("\n[INFO] Chat interrupted by user")
        except Exception as e:
            print(f"[ERROR] Chat error: {e}")
        finally:
            self.disconnect()
    
    def disconnect(self):
        """Close connection to server"""
        if self.client_socket:
            self.client_socket.close()
            print("[DISCONNECTED] Connection closed.")

def main():
    """Main function with command line argument support"""
    host = 'localhost'
    port = 12345
    
    # Check for command line arguments
    if len(sys.argv) == 2:
        host = sys.argv[1]
    elif len(sys.argv) == 3:
        host = sys.argv[1]
        try:
            port = int(sys.argv[2])
        except ValueError:
            print("[ERROR] Port must be a number")
            sys.exit(1)
    elif len(sys.argv) > 3:
        print("Usage: python3 client.py [host] [port]")
        print("Default: localhost 12345")
        sys.exit(1)
    
    # Create and start client
    client = ChatClient(host, port)
    client.start_chat()

if __name__ == "__main__":
    main()
