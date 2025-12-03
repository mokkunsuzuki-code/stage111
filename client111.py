# client111.py
import socket
from pathlib import Path
import mimetypes

from qsp_108_protocol import qsp108_encrypt

HOST = "127.0.0.1"
PORT = 5011  # Stage111用のポート

# サーバーと共有していると仮定する QKD由来の鍵（デモ用）
DEMO_QKD_KEY = b"QSP-108-DEMO-KEY-" * 4  # server111.py と同じ

# 送信したいファイルのパスをここに指定
# 例: "sample_message.txt", "test_image.png", "document.pdf" など
FILE_TO_SEND = "sample_message.txt"


def run_client():
    print("[CLIENT] Stage111 file client started.")
    file_path = Path(FILE_TO_SEND)

    if not file_path.exists():
        raise FileNotFoundError(f"{file_path} が見つかりません。パスを確認してください。")

    # ファイル読み込み（バイナリ）
    data = file_path.read_bytes()
    print(f"[CLIENT] Read file: {file_path} ({len(data)} bytes)")

    # MIMEタイプを推定（例: image/png, application/pdf など）
    mime_type, _ = mimetypes.guess_type(str(file_path))
    if mime_type is None:
        mime_type = "application/octet-stream"

    print(f"[CLIENT] Detected MIME type: {mime_type}")

    # QSP-108 で暗号化
    cipher_obj = qsp108_encrypt(
        qkd_key=DEMO_QKD_KEY,
        plaintext=data,
        role="client",
        purpose="stage111_file_transfer",
        extra_context={
            "filename": file_path.name,
            "mime_type": mime_type,
        },
    )

    json_data = cipher_obj.to_json().encode("utf-8")

    # サーバーへ送信
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        print(f"[CLIENT] Connecting to {HOST}:{PORT} ...")
        s.connect((HOST, PORT))
        s.sendall(json_data)
        print("[CLIENT] Encrypted file sent.")

        # サーバーからの応答
        response = s.recv(1024)
        print("[CLIENT] Server reply:", response.decode("utf-8"))


if __name__ == "__main__":
    run_client()

