import socket  # Import modul socket untuk membuat koneksi jaringan TCP
import threading  # Import modul threading untuk menjalankan banyak koneksi client secara bersamaan

HOST = ''  # Dikosongkan agar server bisa menerima koneksi dari semua IP di komputer ini
PORT = 1209  # Port yang digunakan oleh server untuk listen

def handle_client(connection, address):  # Fungsi untuk menangani 1 client secara individual
    try:
        request = connection.recv(1024).decode()  # Terima request dari client (maksimum 1024 byte), lalu decode dari byte ke string
        print(f"Request from {address}:")  # Tampilkan alamat client
        print(request)  # Tampilkan isi request yang dikirim client

        lines = request.split('\r\n')  # Pisahkan request per baris
        if lines:  # Pastikan ada baris dalam request
            parts = lines[0].split()  # Ambil baris pertama (GET /nama_file HTTP/1.1), lalu pecah per spasi
            if len(parts) >= 2 and parts[0] == 'GET':  # Pastikan formatnya sesuai permintaan GET
                filename = parts[1].lstrip('/')  # Ambil nama file yang diminta, dan hilangkan '/' di depannya
                try:
                    with open(filename, 'r') as file:  # Coba buka file tersebut
                        content = file.read()  # Jika berhasil, baca seluruh isinya
                    header = "HTTP/1.1 200 OK\r\n\r\n"  # Buat header respon HTTP jika berhasil
                    response = header + content  # Gabungkan header dan isi file sebagai respon
                except FileNotFoundError:  # Jika file tidak ditemukan
                    response = "HTTP/1.1 404 Not Found\r\n\r\n"  # Kirim respon 404
                connection.sendall(response.encode())  # Kirim respon ke client (dalam format byte)
    except Exception as e:  # Jika terjadi error saat menangani client
        print(f"Error server tidak berjalan {address}: {e}")  # Tampilkan pesan error
    finally:
        connection.close()  # Tutup koneksi dengan client setelah selesai

def start_server():  # Fungsi utama untuk menjalankan server
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:  # Buat socket dengan protokol TCP
        server_socket.bind((HOST, PORT))  # Bind socket ke alamat dan port tertentu
        server_socket.listen(5)  # Server mulai listen, dan dapat menangani hingga 5 koneksi yang menunggu
        print(f"Server telah berjalan di port {PORT}")  # Tampilkan informasi bahwa server sudah aktif

        while True:  # Loop utama server agar bisa menangani banyak client
            conn, addr = server_socket.accept()  # Terima koneksi masuk dari client
            thread = threading.Thread(target=handle_client, args=(conn, addr))  # Buat thread baru untuk setiap client
            thread.start()  # Jalankan thread-nya (handle_client berjalan di background untuk tiap client)

if __name__ == '__main__':  # Jika program dijalankan langsung (bukan di-import)
    start_server()  # Jalankan fungsi utama server
