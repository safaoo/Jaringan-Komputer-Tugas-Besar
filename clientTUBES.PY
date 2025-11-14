import socket                  # Import modul socket untuk komunikasi jaringan
import sys                     # Import modul sys untuk akses argumen dari command line

def start_client():            # Fungsi utama untuk menjalankan client
    if len(sys.argv) != 4:     # Periksa apakah jumlah argumen command line tepat (harus 4)
        print("Susunan seperti ini : client.py server_host server_port filename")  # Tampilkan pesan jika salah
        return                 # Keluar dari fungsi jika argumen salah

    server_host = sys.argv[1]          # Ambil alamat host server dari argumen
    server_port = int(sys.argv[2])    # Ambil port server dari argumen, konversi ke integer
    filename = sys.argv[3]            # Ambil nama file yang diminta dari argumen

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:  # Buat socket TCP IPv4
        client_socket.connect((server_host, server_port))  # Hubungkan ke server dengan host dan port

        # Buat permintaan HTTP GET sesuai format HTTP/1.1
        request_line = f"GET /{filename} HTTP/1.1\r\nHost: {server_host}\r\n\r\n"
        client_socket.sendall(request_line.encode())       # Kirim permintaan ke server dalam bentuk byte

        response = b""                                     # Buffer untuk menyimpan respon dalam bentuk byte
        while True:                                        # Loop untuk menerima data dari server
            data = client_socket.recv(1024)                # Terima data max 1024 byte per iterasi
            if not data:                                   # Jika tidak ada data lagi (EOF)
                break                                      # Keluar dari loop
            response += data                               # Tambahkan data yang diterima ke buffer

        print(response.decode())                           # Cetak respon setelah di-decode ke string

if __name__ == "__main__":     # Jalankan hanya jika file ini dijalankan langsung
    start_client()             # Panggil fungsi utama client
