"""Wiki 문서 로컬 서버. 편집 기능(wiki-edit.js)의 저장을 받기 위해 PUT만 얹었다.

    python Wiki/System/serve.py          →  서버만 띄운다
    python Wiki/System/serve.py --open   →  띄운 뒤 브라우저로 index.html을 연다

**배치는 모든 위키에서 같다** — index.html · launcher.cmd · wiki.port · Docs/ · System/.
이 파일은 System/에 있고 위키 루트는 그 부모다. 배치가 다르면 뜨지 않는다.

**포트는 이 파일에 적지 않는다.** index.html 옆의 `wiki.port`에서 읽는다 —
위키마다 달라야 하는 유일한 값이라, 소스에 박아 두면 사본이 영영 같아질 수 없다.
같은 이유로 브라우저를 여는 것도 여기서 한다(전에는 wiki.cmd가 URL을 알아야 했다).
이 파일은 여러 위키에서 **바이트 단위로 같다.** 위키 관련 코드는 별도 프로젝트에서 관리하고
여기로는 사본이 내려온다 — **각 위키에서 직접 고치지 않는다.**

file://로 열면 편집 버튼이 아예 뜨지 않는다 — 브라우저가 파일에 쓸 방법이 없기 때문.
"""
import http.server
import io
import os
import socketserver
import sys
import webbrowser

DEFAULT_PORT = 8760


def wiki_root():
    """위키 루트는 이 파일이 든 System/의 부모다.

    전에는 index.html을 위로 찾아 올라가 평평한 배치까지 받아들였다. 배치를 통일한 뒤로
    그 유연함은 「어디에 두든 알아서 돈다」는 뜻이 되어 **배치가 다시 갈릴 여지**만 남긴다.
    그래서 자리를 못박고, 맞지 않으면 조용히 엉뚱한 폴더를 서빙하는 대신 여기서 죽는다.
    """
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if not os.path.isfile(os.path.join(root, "index.html")):
        raise SystemExit(
            "위키 배치가 맞지 않는다 — %s 에 index.html이 없다.\n"
            "serve.py는 <위키>/System/ 에 있어야 한다." % root)
    return root


def wiki_port(root):
    """`wiki.port` 한 줄을 읽는다. 없거나 숫자가 아니면 기본값으로 돌되 그 사실을 알린다.

    조용히 기본값으로 넘어가면 두 위키가 같은 포트를 잡고, 나중에 뜬 쪽이 죽은 채로
    먼저 뜬 위키를 보게 된다 — 그 혼동이 애초에 포트를 나눈 이유다.
    """
    path = os.path.join(root, "wiki.port")
    try:
        raw = io.open(path, encoding="utf-8").read().strip()
    except OSError:
        print("wiki.port가 없다 — 기본 포트 %d로 뜬다. 위키가 둘 이상이면 만들어 둘 것." % DEFAULT_PORT)
        return DEFAULT_PORT
    try:
        return int(raw)
    except ValueError:
        print("wiki.port를 숫자로 못 읽었다(%r) — 기본 포트 %d로 뜬다." % (raw, DEFAULT_PORT))
        return DEFAULT_PORT


ROOT = wiki_root()
PORT = wiki_port(ROOT)


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_PUT(self):
        path = self.translate_path(self.path)  # cwd 밖으로 못 나감(상위 경로 정규화됨)
        if not path.lower().endswith(".html") or not os.path.isfile(path):
            self.send_error(403, "only existing .html")
            return
        data = self.rfile.read(int(self.headers["Content-Length"]))
        with open(path, "wb") as f:
            f.write(data)
        self.send_response(204)
        self.end_headers()

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


if __name__ == "__main__":
    os.chdir(ROOT)
    url = "http://127.0.0.1:%d/index.html" % PORT
    # allow_reuse_address는 일부러 끈다 — Windows에선 이미 쓰는 포트를 뺏어버려서
    # 서버가 두 번 뜬 걸 모른 채로 굴러가게 된다. 그냥 "포트 사용 중"으로 죽는 게 낫다.
    with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
        print("%s  (Ctrl+C 종료)" % url)
        # 여는 것은 bind가 끝난 뒤다 — 여기까지 왔으면 포트를 잡은 게 확실하므로
        # 「서버는 죽었는데 브라우저는 옆 위키를 보여주는」 경우가 생기지 않는다.
        if "--open" in sys.argv[1:]:
            webbrowser.open(url)
        httpd.serve_forever()
