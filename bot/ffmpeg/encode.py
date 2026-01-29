#!/usr/bin/env python3
"""Encoding and format conversion helpers"""
import os
from typing import Tuple, Callable
from .core import FFmpeg

async def convert_format(input_path: str, fmt: str, output_path: str, progress_callback: Callable=None, duration: float=None) -> Tuple[bool,str]:
    # Construct ffmpeg args for format conversion
    base_cmd = ['-c:v','copy','-c:a','copy','-f',fmt]
    ff = FFmpeg(input_path, output_path)
    return await ff.run_ffmpeg(base_cmd[:-1] + ["-f", fmt], progress_callback=progress_callback, duration=duration)

async def encode_video(input_path: str, output_path: str, video_bitrate: str='1000k', audio_bitrate: str='192k', progress_callback: Callable=None, duration: float=None, **kwargs) -> Tuple[bool,str]:
    cmd = ['-c:v','libx264','-b:v',video_bitrate,'-c:a','aac','-b:a',audio_bitrate]
    ff = FFmpeg(input_path, output_path)
    success, result = await ff.run_ffmpeg(cmd, progress_callback=progress_callback, duration=duration)
    if success:
        return True, output_path
    return False, result

async def compress_video(input_path: str, output_path: str, crf: int=28, preset: str='medium', progress_callback: Callable=None, duration: float=None) -> Tuple[bool,str]:
    cmd = ['-c:v','libx264','-crf',str(crf),'-preset',preset,'-c:a','copy']
    ff = FFmpeg(input_path, output_path)
    success, result = await ff.run_ffmpeg(cmd, progress_callback=progress_callback, duration=duration)
    if success:
        return True, output_path
    return False, result

async def change_speed(input_path: str, output_path: str, speed: float=1.0, progress_callback: Callable=None, duration: float=None) -> Tuple[bool,str]:
    # Adjust tempo for audio and set PTS for video
    vf = f"setpts={1/speed}*PTS"
    af = f"atempo={speed}" if 0.5<=speed<=2.0 else None
    cmd = ['-vf', vf]
    if af:
        cmd += ['-af', af]
    cmd += ['-c:v','libx264','-c:a','aac']
    ff = FFmpeg(input_path, output_path)
    success, result = await ff.run_ffmpeg(cmd, progress_callback=progress_callback, duration=duration)
    if success:
        return True, output_path
    return False, result

async def rotate_video(input_path: str, output_path: str, rotation: str='right', progress_callback: Callable=None, duration: float=None) -> Tuple[bool,str]:
    # rotation: right, left, flipv, fliph
    transpose_map = {'right':'1','left':'2'}
    if rotation in transpose_map:
        cmd = ['-vf', f"transpose={transpose_map[rotation]}", '-c:a','copy']
    elif rotation == 'flipv':
        cmd = ['-vf','vflip','-c:a','copy']
    elif rotation == 'fliph':
        cmd = ['-vf','hflip','-c:a','copy']
    else:
        cmd = ['-c','copy']
    ff = FFmpeg(input_path, output_path)
    success, result = await ff.run_ffmpeg(cmd, progress_callback=progress_callback, duration=duration)
    if success:
        return True, output_path
    return False, result
