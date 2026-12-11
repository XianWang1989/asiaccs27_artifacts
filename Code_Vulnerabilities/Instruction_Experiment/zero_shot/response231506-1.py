from autobahn.twisted.websocket import WebSocketClientProtocol, WebSocketClientFactory, connectWS
from twisted.internet import reactor
import queue  # For Python 3; use `import Queue` for Python 2

class BridgeSocket(WebSocketClientProtocol):
    def onOpen(self):
        self.sendHello()

    def sendHello(self):
        self.sendMessage(b"hello")  # Use bytes in Autobahn

    def onMessage(self, payload, isBinary):
        print("Received:", payload)
        # Add message to the queue stored in the factory
        self.factory.producer_queue.put(payload)

class MyWebSocketClientFactory(WebSocketClientFactory):
    def __init__(self, url, producer_queue):
        super().__init__(url)
        self.producer_queue = producer_queue
        self.protocol = BridgeSocket  # Assign class, not instance

# Set up and run
job_queue = queue.Queue()
factory = MyWebSocketClientFactory("ws://localhost:7096", job_queue)
connectWS(factory)
reactor.run()
