#!/usr/bin/env python3
"""
Test script for the chat client
"""
import socket
import time

def test_client():
    # Connect to server
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        print("Connecting to server...")
        client.connect(('localhost', 12345))
        print("Connected successfully!")
        
        # Test messages
        test_messages = [
            "Hello Server!",
            "This is a test message",
            "Testing the communication",
            "quit"
        ]
        
        for message in test_messages:
            print(f"\nSending: {message}")
            client.send(message.encode('utf-8'))
            
            # Receive response
            response = client.recv(1024).decode('utf-8')
            print(f"Server response: {response}")
            
            if message.lower() == 'quit':
                break
                
            time.sleep(1)  # Wait a bit between messages
            
    except Exception as e:
        print(f"Error: {e}")
    finally:
        client.close()
        print("Client disconnected")

if __name__ == "__main__":
    test_client()
