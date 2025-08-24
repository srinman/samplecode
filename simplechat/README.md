# Simple Socket Chat Application

A basic Python socket-based chat application demonstrating client-server communication that can be monitored with Wireshark.

## Files

- `server.py` - Socket server that listens for connections and responds to messages
- `client.py` - Chat client that connects to the server and sends messages

## Features

- **Server**: Listens on localhost:12345, handles multiple clients, displays "Awesome. I got your message" responses
- **Client**: Simple chat interface for sending messages to the server
- **Plain text communication**: Perfect for network traffic analysis with Wireshark

## Usage

### 1. Start the Server

```bash
cd simplechat
python3 server.py
```

The server will start listening on `localhost:12345` and display:
```
[STARTING] Server is listening on localhost:12345
[INFO] Waiting for connections...
[INFO] Press Ctrl+C to stop the server
```

### 2. Connect with Client

In a new terminal:

```bash
cd simplechat
python3 client.py
```

You can also specify a different host/port:
```bash
python3 client.py localhost 12345
python3 client.py 192.168.1.100 8080
```

### 3. Chat Interface

Once connected, you'll see:
```
Welcome to Simple Chat Client!
Type your messages and press Enter to send
Type 'quit' to exit
```

Type messages and press Enter. The server will respond with:
```
Awesome. I got your message: 'your message here'
```

Type `quit` to disconnect.

## Monitoring with Wireshark

To monitor the network traffic:

### 1. Install Wireshark
- **macOS**: `brew install --cask wireshark` or download from [wireshark.org](https://www.wireshark.org/)
- **Linux**: `sudo apt-get install wireshark` or equivalent
- **Windows**: Download from [wireshark.org](https://www.wireshark.org/)

### 2. Start Wireshark Capture

1. Launch Wireshark
2. Select the **Loopback** interface (for localhost traffic)
3. Start capturing
4. Apply filter: `tcp.port == 12345` to see only our chat traffic

### 3. Run the Chat Application

1. Start the server: `python3 server.py`
2. Start the client: `python3 client.py`
3. Send some messages in the client

### 4. Analyze Traffic in Wireshark

You'll see:
- **TCP handshake** (SYN, SYN-ACK, ACK) when client connects
- **Data packets** containing your plain text messages
- **Server responses** with "Awesome. I got your message"
- **Connection teardown** when client disconnects

#### What to Look For:
- **Source/Destination**: localhost (127.0.0.1) on both ends
- **Protocol**: TCP
- **Port**: 12345
- **Data**: Your plain text messages (unencrypted)

#### Example Wireshark Filter Commands:
```
tcp.port == 12345                    # Show only our chat traffic
tcp.port == 12345 and tcp.flags.push # Show only data packets
frame contains "Awesome"             # Show packets containing server responses
```

## Security Note

This application sends **plain text** over the network, making it perfect for demonstrating how unencrypted communications can be intercepted and read. In production applications, you should use:

- **TLS/SSL encryption** (HTTPS, secure WebSockets)
- **VPNs** for network-level encryption
- **Message encryption** at the application level

## Extending the Application

You can modify the code to:
- Add multiple client support with broadcasting
- Implement user authentication
- Add message timestamps
- Save chat history to files
- Add encryption/decryption

## Troubleshooting

**Server won't start**: Check if port 12345 is already in use
```bash
lsof -i :12345
```

**Client can't connect**: Ensure the server is running first

**Permission denied on macOS**: You may need to grant Python network access in System Preferences > Security & Privacy
