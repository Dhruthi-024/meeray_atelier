import http.server
import socketserver
import json
import os
import urllib.parse

PORT = 8081
DB_FILE = 'users.json'

# Initialize DB if down
if not os.path.exists(DB_FILE):
    with open(DB_FILE, 'w') as f:
        json.dump([], f)

class AuthHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_POST(self):
        if self.path == '/api/signup':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            user_data = json.loads(post_data)
            
            with open(DB_FILE, 'r') as f:
                users = json.load(f)
                
            # Check if user exists
            for u in users:
                if u.get('identifier') == user_data.get('identifier'):
                    self.send_response(400)
                    self.send_header('Content-type', 'application/json')
                    self.end_headers()
                    self.wfile.write(json.dumps({'error': 'User with this email or phone already exists. Please log in.'}).encode())
                    return
            
            users.append(user_data)
            with open(DB_FILE, 'w') as f:
                json.dump(users, f, indent=4)
                
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'message': 'User created successfully'}).encode())

        elif self.path == '/api/login':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            login_data = json.loads(post_data)
            
            with open(DB_FILE, 'r') as f:
                users = json.load(f)
                
            for u in users:
                if u.get('identifier') == login_data.get('identifier') and u.get('password') == login_data.get('password'):
                    self.send_response(200)
                    self.send_header('Content-type', 'application/json')
                    self.end_headers()
                    self.wfile.write(json.dumps({'message': 'Login successful', 'name': u.get('name')}).encode())
                    return
                    
            self.send_response(401)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'error': 'Invalid username or password.'}).encode())
        else:
            self.send_response(404)
            self.end_headers()

# Custom fix: serve index.html for root path '/'
    def do_GET(self):
        if self.path == '/':
            self.path = '/index.html'
        return http.server.SimpleHTTPRequestHandler.do_GET(self)

if __name__ == '__main__':
    with socketserver.TCPServer(("", PORT), AuthHandler) as httpd:
        print(f"Serving at port {PORT}")
        httpd.serve_forever()
