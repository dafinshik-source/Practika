"""Бот-ловушка: следит за группами-барахолками VK и присылает уведомления в Telegram.

Запуск:
    python bot.py --demo     проверка на примере, без интернета и токенов
    python bot.py --once     один проход по группам
    python bot.py            постоянная работа
Только стандартная библиотека Python 3.8+.
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
VK_VERSION = "5.199"


def normalize(text):
    return text.lower().replace("ё", "е")


def find_keywords(text, keywords, stop_words=()):
    """Возвращает найденные ключевые слова. Слово ищется с начала: 'велосипед' найдёт 'велосипеды'."""
    text = normalize(text)

    def has(word):
        word = normalize(word).strip()
        return bool(word) and re.search(r"(?<!\w)" + re.escape(word), text) is not None

    if any(has(w) for w in stop_words):
        return []
    return [w for w in keywords if has(w)]


def request_json(url, params):
    data = urllib.parse.urlencode(params).encode()
    with urllib.request.urlopen(url, data=data, timeout=20) as response:
        return json.load(response)


def vk_posts(group, token, count=50):
    """Последние записи открытой группы. group — короткое имя из ссылки vk.com/<имя>."""
    params = {"access_token": token, "v": VK_VERSION, "count": count}
    match = re.fullmatch(r"(?:club|public)(\d+)", group)
    if match:
        params["owner_id"] = "-" + match.group(1)
    else:
        params["domain"] = group
    answer = request_json("https://api.vk.com/method/wall.get", params)
    if "error" in answer:
        raise RuntimeError("VK: " + answer["error"].get("error_msg", "неизвестная ошибка"))
    return answer["response"]["items"]


def telegram_send(token, chat_id, text):
    answer = request_json(f"https://api.telegram.org/bot{token}/sendMessage",
                          {"chat_id": chat_id, "text": text})
    if not answer.get("ok"):
        raise RuntimeError("Telegram: " + str(answer.get("description")))


def message(group, post, words):
    link = f"https://vk.com/wall{post['owner_id']}_{post['id']}"
    return f"Найдено: {', '.join(words)}\nГруппа: {group}\n\n{post['text'][:500]}\n\n{link}"


def load_seen(path):
    try:
        return set(json.loads(path.read_text(encoding="utf-8")))
    except (FileNotFoundError, ValueError):
        return set()


def save_seen(path, seen):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(sorted(seen)), encoding="utf-8")
    temp.replace(path)  # файл не останется наполовину записанным


def check(config, seen, fetch, send):
    """Один проход по группам. Возвращает число отправленных уведомлений."""
    sent = 0
    for group in config["groups"]:
        try:
            posts = fetch(group)
        except Exception as error:  # одна недоступная группа не останавливает остальные
            print(f"[{group}] не прочитана: {error}")
            continue
        for post in reversed(posts):  # от старых к новым
            key = f"{post['owner_id']}_{post['id']}"
            if key in seen:
                continue
            words = find_keywords(post.get("text", ""), config["keywords"], config.get("stop_words", []))
            if words:
                try:
                    send(message(group, post, words))
                except Exception as error:  # не помечаем: отправим в следующий проход
                    print(f"Не отправлено {key}: {error}")
                    continue
                sent += 1
            seen.add(key)
    return sent


def demo():
    config = {"groups": ["demo"], "keywords": ["велосипед", "коляска"], "stop_words": ["куплю"]}
    texts = ["Продам велосипед, почти новый", "Куплю коляску", "Отдам диван",
             "Коляска 2 в 1, недорого"]
    posts = [{"owner_id": -1, "id": i, "text": t} for i, t in enumerate(texts, 1)][::-1]
    seen = set()
    first = check(config, seen, lambda g: posts, print)
    second = check(config, seen, lambda g: posts, print)
    print(f"Первый проход: {first} уведомления, повторный: {second}")


def main():
    if "--demo" in sys.argv:
        return demo()
    try:
        config = json.loads((HERE / "config.json").read_text(encoding="utf-8"))
        vk = os.environ["VK_TOKEN"]
        tg = os.environ["TG_TOKEN"]
        chat = os.environ["TG_CHAT_ID"]
    except FileNotFoundError:
        sys.exit("Нет config.json рядом с bot.py")
    except KeyError as error:
        sys.exit(f"Не задана переменная окружения {error}")

    state = HERE / "seen.json"
    seen = load_seen(state)
    while True:
        sent = check(config, seen, lambda g: vk_posts(g, vk),
                     lambda text: telegram_send(tg, chat, text))
        save_seen(state, seen)
        print(time.strftime("%H:%M:%S"), "отправлено:", sent)
        if "--once" in sys.argv:
            return
        time.sleep(max(30, config.get("interval_seconds", 120)))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nОстановлено")
