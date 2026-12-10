import socket
import ssl
import tkinter


class URL:
    # コンストラクタ：URL文字列を受け取り、オブジェクトを初期化します
    def __init__(self, url):
        # スキームと残りのURLを分割します
        self.scheme, url = url.split("://", 1)
        # スキームが 'http' または 'https' であることを確認します
        assert self.scheme in ["http", "https"]
        # スキームに基づいてデフォルトのポートを設定します
        if self.scheme == "http":
            self.port = 80
        elif self.scheme == "https":
            self.port = 443
        # URLにパス区切りの'/'がなければ追加します
        if "/" not in url:
            url = url + "/"
        # ホストと残りのURL(パス)を分解します
        self.host, url = url.split("/", 1)
        # パスを'/'から始まるように設定します
        self.path = "/" + url
        # ホスト名にポートが含まれているか確認します
        if ":" in self.host:
            # ホスト名とポート番号を分割します
            self.host, port = self.host.split(":", 1)
            # ポート番号を整数に変換します
            self.port = int(port)

    # Webページをリクエストするメソッド
    def request(self):
        # TIP/IPソケットを作成します
        s = socket.socket(
            family=socket.AF_INET,  # IPv4アドレスファミリー
            type=socket.SOCK_STREAM,  # ストリームソケットタイプ(TCP)
            proto=socket.IPPROTO_TCP,  # TCPプロトコル
        )
        # 指定されたホストとポートに接続します
        s.connect((self.host, self.port))
        # HTTPSスキームの場合、SSL/TLSでソケットをラップします
        if self.scheme == "https":
            ctx = ssl.create_default_context()
            s = ctx.wrap_socket(s, server_hostname=self.host)
        # GETリクエスト文字列を作成します
        request = "GET {} HTTP/1.0\r\n".format(self.path)
        # HOSTヘッダーを追加します
        request += "Host: {}\r\n".format(self.host)
        # ヘッダーの終わりを示す空行を追加します
        request += "\r\n"
        # リクエストをUTF-8でエンコードして送信します
        s.send(request.encode("utf8"))
        # ソケットからファイルのようなオブジェクトを作成します
        response = s.makefile("r", encoding="utf8", newline="\r\n")
        # レスポンスの最初の行（ステータスライン）を読み取ります
        statusline = response.readline()
        # ステータスラインをバージョン、ステータスコード、説明に分割します
        version, status, explanation = statusline.split(" ", 2)
        # レスポンスヘッダーを格納するディクショナリを初期化します
        response_headers = {}
        # ヘッダーを読み取るループ
        while True:
            line = response.readline()
            # 空行はヘッダーの終わりを示します
            if line == "\r\n":
                break
            # ヘッダー名と値をコロンで分割します
            header, value = line.split(":", 1)
            # ヘッダー名を小文字に正規化し、値の前後の空白を削除してディクショナリに追加
            response_headers[header.casefold()] = value.strip()
        # Transfer-Encodingヘッダーがないことを確認します
        assert "transfer-encoding" not in response_headers
        # Content-Encodingヘッダーがないことを確認します
        assert "content-encoding" not in response_headers
        # レスポンスのボディを読み取ります
        content = response.read()
        # ソケットを閉じます
        s.close()
        # レスポンスのボディを返します
        return content


# HTML本文を表示する関数
def show(body):
    in_tag = False
    for c in body:
        if c == "<":
            # タグの開始
            in_tag = True
        elif c == ">":
            # タグの終了
            in_tag = False
        elif not in_tag:
            # タグの外の文字を出力
            print(c, end="")


WIDTH, HEIGHT = 800, 600


class Browser:
    def __init__(self):
        self.window = tkinter.Tk()
        self.canvas = tkinter.Canvas(self.window, width=WIDTH, height=HEIGHT)
        self.canvas.pack()

    # URLからWebページを読み込み、表示する関数
    def load(self, url):
        body = url.request()
        show(body)
        # 長方形を描画 (左上: 10, 20, 右下: 400, 300)
        self.canvas.create_rectangle(10, 20, 400, 300)
        # 円を描画 (左上: 100, 100, 右下: 150, 150)
        self.canvas.create_oval(100, 100, 150, 150)
        # テキストを描画 (位置: 200, 150)
        self.canvas.create_text(200, 150, text="Hi!")


if __name__ == "__main__":
    import sys

    # コマンドライン引数からURLを取得して読み込みます
    Browser().load(URL(sys.argv[1]))
    tkinter.mainloop()
