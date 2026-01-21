# -*- coding: utf-8 -*-
"""
gTTS クイックテスト
"""

from gtts import gTTS

# 日本語テキストを音声に変換
text = "こんにちは！これはGoogleのテキスト読み上げ機能のテストです。AIの世界へようこそ！"

tts = gTTS(text=text, lang='ja')
tts.save("test_output.mp3")

print("Done! Audio saved to: test_output.mp3")
