
import yt_dlp
import os


def download_instagram(url: str, path: str) -> str | None:
    os.makedirs(path, exist_ok=True)

    ydl_opts = {
        "outtmpl": f'{path}%(title)s.%(ext)s',
        "quiet": True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            return filename
    except Exception as e:
        print(f'Error:{e}')
        return None
