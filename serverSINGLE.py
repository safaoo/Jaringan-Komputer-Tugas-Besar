import socket  # Import modul socket untuk membuat server TCP

HOST = ''  # Host kosong berarti server akan listen di semua interface yang tersedia
PORT = 1209  # Port yang digunakan oleh server

def handle_client(connection, address):  # Fungsi ini menangani koneksi dari satu client
    try: 
        request = connection.recv(1024).decode()  # Menerima request dari client (maks 1024 byte) dan decode dari byte ke string
        print(f"Request dari {address}:")  # Menampilkan alamat client yang mengirim request
        print(request)  # Menampilkan isi request-nya

        lines = request.split('\r\n')  # Memecah request berdasarkan baris
        if lines:  # Jika ada isi request
            parts = lines[0].split()  # Ambil baris pertama (request line), lalu pecah per spasi
            if len(parts) >= 2 and parts[0] == 'GET':  # Cek apakah itu permintaan GET dan formatnya benar
                filename = parts[1].lstrip('/')  # Ambil nama file, hilangkan tanda '/' di awal
                try:  
                    with open(filename, 'r') as file:  # Coba buka file yang diminta
                        content = file.read()  # Jika berhasil, baca seluruh isi file
                    header = "HTTP/1.1 200 OK\r\n\r\n"  # Buat header HTTP untuk status OK
                    response = header + content  # Gabungkan header dan isi file sebagai respon
                except FileNotFoundError:  # Jika file tidak ditemukan
                    response = "HTTP/1.1 404 Not Found\r\n\r\n"  # Kirim respon 404 Not Found
                connection.sendall(response.encode())  # Kirim respon ke client (dalam bentuk byte)
    except Exception as e:  # Tangani jika ada error saat memproses permintaan
        print(f"Terjadi kesalahan saat menangani {address}: {e}")  # Tampilkan pesan error
    finally:
        connection.close()  # Tutup koneksi dengan client (apapun hasilnya)

def start_server():  # Fungsi untuk memulai server
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:  # Buat socket TCP
        server_socket.bind((HOST, PORT))  # Pasang (bind) socket ke alamat dan port yang ditentukan
        server_socket.listen(1)  # Jalankan server untuk menerima 1 koneksi dalam antrean
        print(f"Server singlethread telah berjalan di port {PORT}")  # Info bahwa server aktif

        while True:  # Server berjalan terus-menerus (infinite loop)
            conn, addr = server_socket.accept()  # Menerima koneksi dari client
            handle_client(conn, addr)  # Oper koneksi ke fungsi handle_client

if __name__ == '__main__':  # Jika script dijalankan langsung
    start_server()  # Panggil fungsi untuk menjalankan server
