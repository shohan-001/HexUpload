import FFmpeg


def extract_audio(input_path, output_path):
    try:
        FFmpeg.run_ffmpeg(f'-i {input_path} -q:a 0 -map a {output_path}')
        return (True, output_path)
    except Exception as e:
        return (False, str(e))


def extract_video(input_path, output_path):
    try:
        FFmpeg.run_ffmpeg(f'-i {input_path} -c:v copy -an {output_path}')
        return (True, output_path)
    except Exception as e:
        return (False, str(e))


def extract_subtitles(input_path, output_path):
    try:
        FFmpeg.run_ffmpeg(f'-i {input_path} -c:s srt {output_path}')
        return (True, output_path)
    except Exception as e:
        return (False, str(e))


def extract_thumbnail(input_path, output_path):
    try:
        FFmpeg.run_ffmpeg(f'-i {input_path} -ss 00:00:01.000 -vframes 1 {output_path}')
        return (True, output_path)
    except Exception as e:
        return (False, str(e))


def extract_screenshots(input_path, output_path, timestamp):
    try:
        FFmpeg.run_ffmpeg(f'-i {input_path} -ss {timestamp} -vframes 1 {output_path}')
        return (True, output_path)
    except Exception as e:
        return (False, str(e))


def remove_audio(input_path):
    try:
        new_output_path = input_path.replace('.mp4', '_no_audio.mp4')
        FFmpeg.run_ffmpeg(f'-i {input_path} -an {new_output_path}')
        return (True, new_output_path)
    except Exception as e:
        return (False, str(e))


def remove_video(input_path):
    try:
        new_output_path = input_path.replace('.mp4', '_no_video.mp4')
        FFmpeg.run_ffmpeg(f'-i {input_path} -vn {new_output_path}')
        return (True, new_output_path)
    except Exception as e:
        return (False, str(e))


def remove_subtitles(input_path):
    try:
        new_output_path = input_path.replace('.mp4', '_no_subtitles.mp4')
        FFmpeg.run_ffmpeg(f'-i {input_path} -sn {new_output_path}')
        return (True, new_output_path)
    except Exception as e:
        return (False, str(e))
