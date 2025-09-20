import os
import subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer

class BaseCase:
    def handle_file(self, handler, full_path):
        try:
            with open(full_path, 'rb') as reader:
                content = reader.read()
            handler.send_content(content)
        except IOError as msg:
            msg = "'{0}' cannot be read: {1}".format(full_path, msg)
            handler.handle_error(msg)

    def index_path(self, handler):
        return os.path.join(handler.full_path, 'index.html')

    def test(self, handler):
        raise NotImplementedError

    def act(self, handler):
        raise NotImplementedError

class CaseNoFile(BaseCase):
    def test(self, handler):
        return not os.path.exists(handler.full_path)
    def act(self, handler):
        raise FileNotFoundError(f"'{handler.path}' not found")

class CaseExistingFile(BaseCase):
    def test(self, handler):
        return os.path.isfile(handler.full_path)
    def act(self, handler):
        self.handle_file(handler, handler.full_path)

class CaseDirectoryIndexFile(BaseCase):
    def test(self, handler):
        return os.path.isdir(handler.full_path) and os.path.isfile(self.index_path(handler))
    def act(self, handler):
        self.handle_file(handler, self.index_path(handler))

class CaseDirectoryNoIndexFile(BaseCase):
    Listing_Page = """\
<html>
<body>
<ul>
{0}
</ul>
</body>
</html>
"""
    def test(self, handler):
        return os.path.isdir(handler.full_path) and not os.path.isfile(self.index_path(handler))
    def act(self, handler):
        entries = os.listdir(handler.full_path)
        bullets = ['<li>{0}</li>'.format(e) for e in entries if not e.startswith('.')]
        page = self.Listing_Page.format('\n'.join(bullets))
        handler.send_content(page.encode())

class CaseCgiFile(BaseCase):
    def test(self, handler):
        return os.path.isfile(handler.full_path) and handler.full_path.endswith('.py')
    def act(self, handler):
        cmd = ["python3", handler.full_path]
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            handler.send_content(result.stdout.encode())
        except subprocess.CalledProcessError as e:
            handler.handle_error(str(e))

class CaseAlwaysFail(BaseCase):
    def test(self, handler):
        return True
    def act(self, handler):
        raise Exception(f"Unknown object '{handler.path}'")

class RequestHandler(BaseHTTPRequestHandler):
    Cases = [
        CaseNoFile(),
        CaseCgiFile(),
        CaseExistingFile(),
        CaseDirectoryIndexFile(),
        CaseDirectoryNoIndexFile(),
        CaseAlwaysFail()
    ]
    Error_Page = """\
<html>
<body>
<h1>Error accessing {path}</h1>
<p>{msg}</p>
</body>
</html>
"""
    def do_GET(self):
        try:
            self.full_path = os.getcwd() + self.path
            for case in self.Cases:
                if case.test(self):
                    case.act(self)
                    break
        except Exception as msg:
            self.handle_error(msg)

    def handle_error(self, msg):
        content = self.Error_Page.format(path=self.path, msg=msg)
        self.send_content(content.encode(), 404)

    def send_content(self, content, status=200):
        self.send_response(status)
        self.send_header("Content-type", "text/html")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

if __name__ == '__main__':
    server_address = ('', 8080)
    server = HTTPServer(server_address, RequestHandler)
    print("Server running on http://localhost:8080")
    server.serve_forever()
