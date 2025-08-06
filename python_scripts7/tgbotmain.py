import ptbot
import os
from dotenv import load_dotenv
from pytimeparse import parse


def main():
    load_dotenv()
    TG_TOKEN = os.getenv('TG_TOKEN')
    TG_CHAT_ID = '5320558960'

    def reply(chat_id, text):
        seconds = parse(text)
        message_id = bot.send_message(chat_id, "Запускаю таймер...")

        def render_progressbar(total, iteration, prefix='', suffix='',
                               length=30, fill='█', zfill='░'
                               ):
            iteration = min(total, iteration)
            percent = "{0:.1f}"
            percent = percent.format(100 * (iteration / float(total)))
            filled_length = int(length * iteration // total)
            pbar = fill * filled_length + zfill * (length - filled_length)
            return '{0} |{1}| {2}% {3}'.format(prefix, pbar, percent, suffix)

        def notify_progress(secs_left):
            progress = render_progressbar(seconds, seconds - secs_left,
                                          prefix = f"Осталось {secs_left} секунд\n"
                                          )
            bot.update_message(chat_id, message_id, progress)

        def notify():
            bot.send_message(chat_id, "Время вышло!")

        bot.create_countdown(seconds, notify_progress)
        bot.create_timer(seconds, notify)

    bot = ptbot.Bot(TG_TOKEN)
    bot.reply_on_message(reply)
    bot.run_bot()


if __name__ == '__main__':
    main()
