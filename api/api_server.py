from http.server import BaseHTTPRequestHandler, HTTPServer
import json, base64
from dsa.parse_sms import parse_sms

PORT = 8080
USERNAME = "admin"
PASSWORD = "password"

transactions = parse_sms()
transactions_dict = {t['id']: t for t in transactions}

class RequestHandler(BaseHTTPRequestHandler):

    def _authenticate(self):
        auth_header = self.headers.get('Authorization')
        if auth_header is None or not auth_header.startswith('Basic '):
            self.send_response(401)
            self.send_header('WWW-Authenticate', 'Basic realm="API"')
            self.end_headers()
            self.wfile.write(b'Unauthorized')
            return False
        encoded = auth_header.split(' ')[1]
        decoded = base64.b64decode(encoded).decode('utf-8')
        username, password = decoded.split(':')
        if username != USERNAME or password != PASSWORD:
            self.send_response(401)
            self.end_headers()
            self.wfile.write(b'Unauthorized')
            return False
        return True

    def _send_json(self, data, code=200):
        self.send_response(code)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def do_GET(self):
        if not self._authenticate():
            return
        path = self.path.split('/')
        if self.path == '/transactions':
            self._send_json(transactions)
        elif len(path) == 3 and path[1] == 'transactions':
            tx_id = path[2]
            tx = transactions_dict.get(tx_id)
            if tx:
                self._send_json(tx)
            else:
                self._send_json({'error': 'Transaction not found'}, 404)
        else:
            self._send_json({'error': 'Invalid endpoint'}, 404)

    def do_POST(self):
        if not self._authenticate():
            return
        if self.path != '/transactions':
            self._send_json({'error': 'Invalid endpoint'}, 404)
            return
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)
        try:
            new_tx = json.loads(body)
            transactions.append(new_tx)
            transactions_dict[new_tx['id']] = new_tx
            self._send_json(new_tx, 201)
        except Exception as e:
            self._send_json({'error': str(e)}, 400)

    def do_PUT(self):
        if not self._authenticate():
            return
        path = self.path.split('/')
        if len(path) != 3 or path[1] != 'transactions':
            self._send_json({'error': 'Invalid endpoint'}, 404)
            return
        tx_id = path[2]
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)
        try:
            updated_tx = json.loads(body)
            for i, tx in enumerate(transactions):
                if tx['id'] == tx_id:
                    transactions[i] = updated_tx
                    transactions_dict[tx_id] = updated_tx
                    self._send_json(updated_tx)
                    return
            self._send_json({'error': 'Transaction not found'}, 404)
        except Exception as e:
            self._send_json({'error': str(e)}, 400)

    def do_DELETE(self):
        if not self._authenticate():
            return
        path = self.path.split('/')
        if len(path) != 3 or path[1] != 'transactions':
            self._send_json({'error': 'Invalid endpoint'}, 404)
            return
        tx_id = path[2]
        for i, tx in enumerate(transactions):
            if tx['id'] == tx_id:
                transactions.pop(i)
                transactions_dict.pop(tx_id, None)
                self._send_json({'message': 'Deleted'})
                return
        self._send_json({'error': 'Transaction not found'}, 404)

if __name__ == "__main__":
    server = HTTPServer(('localhost', PORT), RequestHandler)
    print(f"Server running on http://localhost:{PORT}")
    server.serve_forever()