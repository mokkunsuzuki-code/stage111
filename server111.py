# server111.py
import socket
from pathlib import Path
import os
import mimetypes

from qsp_108_protocol import qsp108_decrypt, QSP108Ciphertext

HOST = "127.0.0.1"
PORT = 5011  # Stage111用のポート

# クライアントと共有していると仮定する QKD由来の鍵（デモ用）
DEMO_QKD_KEY = b"QSP-108-DEMO-KEY-" * 4  # 68 bytes


def run_server():
    print("[SERVER] Stage111 file server started.")
    print(f"[SERVER] Listening on {HOST}:{PORT} ...")

    qkd_key = DEMO_QKD_KEY

    # 受信ファイル保存用フォルダを作成
    recv_dir = Path("received_files")
    recv_dir.mkdir(exist_ok=True)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen(1)

        conn, addr = s.accept()
        with conn:
            print(f"[SERVER] Client connected from {addr}")

            # 最大 100MB まで受信（必要なら調整）
            raw = conn.recv(100 * 1024 * 1024).decode("utf-8")
            print(f"[SERVER] Received JSON length: {len(raw)} bytes")

            # JSON → QSP108Ciphertext
            cipher_obj = QSP108Ciphertext.from_json(raw)

            # 復号
            plaintext = qsp108_decrypt(qkd_key, cipher_obj)

            # associated_data からファイル情報を取得
            ad = cipher_obj.associated_data
            filename = ad.get("filename", "received_file.bin")
            mime_type = ad.get("mime_type", "application/octet-stream")

            out_path = recv_dir / filename

            # バイナリとして保存
            with open(out_path, "wb") as f:
                f.write(plaintext)

            print(f"[SERVER] Decrypted file saved as: {out_path}")
            print(f"[SERVER] MIME type (from client AAD): {mime_type}")

            conn.sendall(b"OK")


if __name__ == "__main__":
    run_server()
