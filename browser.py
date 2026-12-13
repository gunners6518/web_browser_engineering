import socket
import ssl
import tkinter
import tkinter.font


class Text:
    def __init__(self, text):
        self.text = text


class Tag:
    def __init__(self, tag):
        self.tag = tag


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


# HTML本文からテキストを抽出する関数
def lex(body):
    out = []
    buffer = ""  # テキストまたはタグの内容を一時的に保持
    in_tag = False  # タグ内にいるかどうかのフラグ
    for c in body:
        if c == "<":
            in_tag = True
            # バッファにテキストがあればTextオブジェクトとして追加
            if buffer:
                out.append(Text(buffer))
            buffer = ""  # バッファをクリア
        elif c == ">":
            in_tag = False
            # バッファの内容をtagオブジェクトとして追加
            out.append(Tag(buffer))
            buffer = ""  # バッファをクリア
        else:
            # 文字をバッファに追加
            buffer += c
    # ループ終了後、タグ外でバッファにテキストが残っていれば追加
    if not in_tag and buffer:
        out.append(Text(buffer))
    return out


WIDTH, HEIGHT = 800, 600
HSTEP, VSTEP = 13, 18  # 水平・垂直ステップ
SCROLL_STEP = 100


class Browser:
    def __init__(self):
        self.window = tkinter.Tk()
        self.canvas = tkinter.Canvas(self.window, width=WIDTH, height=HEIGHT)
        self.canvas.pack()
        # スクロール位置を初期化
        self.scroll = 0
        # 下矢印キーにscrolldownをバインド（ウィンドウ作成時に1回だけ）
        self.window.bind("<Down>", self.scrolldown)

    # URLからWebページを読み込み、表示する関数
    def load(self, url):
        body = url.request()
        tokens = lex(body)
        # テキストをレイアウトしてディスプレイリストを取得
        self.display_list = Layout(tokens).display_list
        # ディスプレイリストを描画
        self.draw()

    # ディスプレイリスト display listに基づいてキャンバスに描画するメソッド
    def draw(self):
        # 描画前にキャンバスをクリア
        self.canvas.delete("all")

        for x, y, word, font in self.display_list:
            self.canvas.create_text(
                x, y - self.scroll, text=word, font=font, anchor="nw"
            )

    # 下にスクロールするメソッド
    def scrolldown(self, e):
        self.scroll += SCROLL_STEP
        self.draw()  # 再描画


# テキストのレイアウトを行い、ディスプレイリスト(display_list)を返す関数
class Layout:
    def __init__(self, tokens):
        self.display_list = []
        self.cursor_x = HSTEP
        self.cursor_y = VSTEP
        self.weight = "normal"
        self.style = "roman"
        self.size = 12
        for tok in tokens:
            self.token(tok)  # 各トークンを処理

    def token(self, tok):
        if isinstance(tok, Text):
            # Textトークンはwordメソッドで単語ごとに処理
            for word in tok.text.split():
                self.word(word)
        elif tok.tag == "i":
            self.style = "italic"
        elif tok.tag == "/i":
            self.style = "roman"
        elif tok.tag == "b":
            self.weight = "bold"
        elif tok.tag == "/b":
            self.weight = "normal"
        elif tok.tag == "small":
            self.size -= 2
        elif tok.tag == "/small":
            self.size += 2
        elif tok.tag == "big":
            self.size += 4
        elif tok.tag == "/big":
            self.size -= 4

    def word(self, word):
        font = tkinter.font.Font(
            size=self.size,
            weight=self.weight,
            slant=self.style,
        )
        w = font.measure(word)
        # 単語が右端を超える場合は改行
        if self.cursor_x + w > WIDTH - HSTEP:
            self.cursor_y += font.metrics("linespace") * 1.25
            self.cursor_x = HSTEP  # x座標をリセット
        # ディスプレイリストに単語・座標・フォントを追加
        self.display_list.append((self.cursor_x, self.cursor_y, word, font))
        # カーソルを単語の幅とスペース分だけ進める
        self.cursor_x += w + font.measure(" ")


if __name__ == "__main__":
    import sys

    # コマンドライン引数からURLを取得して読み込みます
    Browser().load(URL(sys.argv[1]))
    tkinter.mainloop()
