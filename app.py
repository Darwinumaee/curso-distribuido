import http.server 
import socketserver 
import os 
import urllib.request 
 
# Puerto donde escucha este servicio 
PORT = 8000 
 
class MyHandler(http.server.SimpleHTTPRequestHandler): 
    def do_GET(self): 
        # Si la ruta es /saludar, respondemos con nuestro nombre (nombre del contenedor) 
        if self.path == '/saludar': 
            self.send_response(200) 
            self.send_header('Content-type', 'text/plain') 
            self.end_headers() 
            # os.uname()[1] nos da el hostname del contenedor 
            self.wfile.write(f"Hola, soy el contenedor: {os.uname()[1]}".encode()) 
            return 
         
        # Si la ruta es /llamar-hermano, intentamos hablar con el otro servicio 
        if self.path == '/llamar-hermano': 
            try: 
                # AQUÍ ESTÁ LA CLAVE: Usamos 'app2' como hostname. 
                # Docker resolverá 'app2' a la IP interna del contenedor hermano. 
                response = urllib.request.urlopen('http://app2:8000/saludar') 
                data = response.read().decode() 
                self.send_response(200) 
                self.end_headers() 
                self.wfile.write(f"Soy App1 y le pregunté a mi hermano. Él respondió: {data}".encode()) 
            except Exception as e: 
                self.send_response(500) 
                self.end_headers() 
                self.wfile.write(f"Error conectando con hermano: {str(e)}".encode()) 
            return 
 
        # Ruta por defecto 
        self.send_response(200) 
        self.end_headers() 
        self.wfile.write(b"Servidor activo. Usa /saludar o /llamar-hermano") 
 
with socketserver.TCPServer(("", PORT), MyHandler) as httpd: 
    print(f"Sirviendo en el puerto {PORT}") 
    httpd.serve_forever()