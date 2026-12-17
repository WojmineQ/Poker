# Punkt wejścia aplikacji na Androida (python-for-android, bootstrap "webview").
# Uruchamia serwer gry na porcie 5000 – okno aplikacji pokazuje http://127.0.0.1:5000
import poker_server

poker_server.main(["--port", "5000", "--time", "60"])
