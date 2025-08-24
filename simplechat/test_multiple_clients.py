#!/usr/bin/env python3
"""
Comprehensive test for the chat application
"""
import socket
import time
import threading

def test_multiple_clients():
    """Test multiple clients connecting simultaneously"""
    
    def client_session(client_id, messages):
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            client.connect(('localhost', 12345))
            print(f"Client {client_id} connected")
            
            for message in messages:
                full_message = f"Client {client_id}: {message}"
                client.send(full_message.encode('utf-8'))
                response = client.recv(1024).decode('utf-8')
                print(f"Client {client_id} got response: {response}")
                time.sleep(0.5)
            
            # Send quit
            client.send("quit".encode('utf-8'))
            response = client.recv(1024).decode('utf-8')
            print(f"Client {client_id} quit response: {response}")
            
        except Exception as e:
            print(f"Client {client_id} error: {e}")
        finally:
            client.close()
            print(f"Client {client_id} disconnected")
    
    # Test with multiple clients
    client_messages = [
        ["Hello from client 1", "How are you?", "Testing multiple clients"],
        ["Hi from client 2", "This is fun!", "Socket programming rocks"],
        ["Client 3 here", "Testing concurrent connections", "Final message"]
    ]
    
    threads = []
    for i, messages in enumerate(client_messages, 1):
        thread = threading.Thread(target=client_session, args=(i, messages))
        threads.append(thread)
        thread.start()
        time.sleep(0.1)  # Stagger connections slightly
    
    # Wait for all clients to finish
    for thread in threads:
        thread.join()
    
    print("\n=== All clients finished ===")

if __name__ == "__main__":
    print("Testing multiple clients...")
    test_multiple_clients()
