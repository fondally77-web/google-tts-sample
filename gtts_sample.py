# -*- coding: utf-8 -*-
"""
Google Text-to-Speech (gTTS) サンプル
テキストを音声ファイル(MP3)に変換します
"""

from gtts import gTTS
import os

def text_to_speech(text, filename="output.mp3", lang="ja"):
    """
    テキストを音声ファイルに変換する
    
    Args:
        text (str): 変換するテキスト
        filename (str): 出力ファイル名
        lang (str): 言語コード (ja=日本語, en=英語)
    """
    print(f"テキスト: {text}")
    print(f"言語: {lang}")
    print(f"出力先: {filename}")
    print("変換中...")
    
    # TTSオブジェクトを作成
    tts = gTTS(text=text, lang=lang)
    
    # MP3ファイルとして保存
    tts.save(filename)
    
    print(f"✓ 音声ファイルを保存しました: {filename}")
    return filename

def main():
    # サンプル1: 日本語テキスト
    text_to_speech(
        text="こんにちは！これはGoogleのテキスト読み上げ機能のテストです。",
        filename="sample_japanese.mp3",
        lang="ja"
    )
    
    # サンプル2: 英語テキスト
    text_to_speech(
        text="Hello! This is a test of Google Text-to-Speech.",
        filename="sample_english.mp3",
        lang="en"
    )
    
    # サンプル3: カスタムテキスト入力
    print("\n" + "="*50)
    custom_text = input("変換したいテキストを入力してください: ")
    if custom_text.strip():
        text_to_speech(
            text=custom_text,
            filename="custom_output.mp3",
            lang="ja"
        )
    
    print("\n完了！生成されたMP3ファイルを再生してみてください。")

if __name__ == "__main__":
    main()
