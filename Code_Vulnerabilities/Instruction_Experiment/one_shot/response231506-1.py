from autobahn.twisted.websocket import WebSocketClientFactory, WebSocketClientProtocol, connectWS
from twisted.internet import reactor
from queue import Queue

# Define your WebSocket client protocol
class BridgeSocket(WebSocketClientProtocol):
    def __init__(self, queue=None):
        super().__init__()
        self.producer_queue = queue

    def onOpen(self):
        self.sendMessage(b"hello")
        print("WebSocket connection open.")

    def onMessage(self, payload, isBinary):
        print("Message received:", payload)
        if self.producer_queue:
            self.producer_queue.put(payload)

# Custom factory to pass the queue
class BridgeSocketFactory(WebSocketClientFactory):
    def __init__(self, url, queue):
        super().__init__(url)
        self.queue = queue

    def buildProtocol(self, addr):
        return BridgeSocket(self.queue)

# Main execution
if __name__ == '__main__':
    job_queue = Queue()
    factory = BridgeSocketFactory("ws://localhost:7096", job_queue)
    connectWS(factory)
    reactor.run()
