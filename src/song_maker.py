from gtts import gTTS
from pydub import AudioSegment
from pydub.generators import Sine
import math
import io

# 1) 노래 가사 (호두가 부른 버전)
lyrics = """
창문 밖엔 바람이 와
지난 하루를 쓰다듬네, 흐흐
손에 쥔 작은 기억들
빛처럼 반짝다 사라져도

우린 또 웃고 또 울며
한길 걸어가네, 후후
별 하나 꺼져도 괜찮아
너의 손은 아직 따뜻하니

먼 길 떠난 그대 이름
달빛에 조용히 불러봐, 흐흐
기억은 장식이 아니니
가벼운 인사로 남겨두렴

때론 농담으로 웃겨주고
또때론 진심으로 안아주리, 후후
삶도 죽음도 한 편의 노래
마지막 소절은 부드럽게

오늘도 너와 내가 여기
같이 걷는 이 길이 있으니, 흐흐
두 손 모아 작은 인사
잘 가라 말고, 잘 있어라
"""

# 2) 간단한 코드 음역(Hz)
CHORDS = {
    "G": [196.00, 246.94, 293.66],   # G3, B3, D4
    "C": [130.81, 261.63, 329.63],   # C3, C4, E4 (혼합)
    "Em": [164.81, 196.00, 246.94],  # E3, G3, B3
    "D": [146.83, 293.66, 369.99]    # D3, D4, F#4
}

def make_chord_audio(chord_name, duration_ms, volume_db=-18):
    """주어진 코드 이름으로 duration_ms 길이의 사인파 코드 오디오 생성."""
    freqs = CHORDS.get(chord_name, CHORDS["G"])
    # 첫 음을 기본으로 만든 뒤 다른 음들을 오버레이
    base = Sine(freqs[0]).to_audio_segment(duration=duration_ms).apply_gain(volume_db)
    for f in freqs[1:]:
        seg = Sine(f).to_audio_segment(duration=duration_ms).apply_gain(volume_db - 4)
        base = base.overlay(seg)
    # 살짝 페이드 인/아웃
    base = base.fade_in(30).fade_out(30)
    return base

def build_background(total_ms, progression=["G","C","Em","D"]):
    """전체 길이에 맞춰 코드 진행을 반복하여 배경 트랙 생성."""
    unit_ms = max(300, total_ms // (len(progression) * 8))  # 기본 단위 길이 설정
    bg = AudioSegment.silent(duration=0)
    i = 0
    while len(bg) < total_ms:
        chord = progression[i % len(progression)]
        chord_seg = make_chord_audio(chord, unit_ms)
        # 간단한 스트럼 효과: 약간 길이 변주
        bg += chord_seg
        i += 1
    # 자르고 약간 낮은 볼륨으로 맞춤
    bg = bg[:total_ms].apply_gain(-6)
    return bg

def main():
    # 1) TTS로 가사 음성 생성 (한국어)
    tts = gTTS(lyrics, lang="ko")
    tts_fp = io.BytesIO()
    tts.write_to_fp(tts_fp)
    tts_fp.seek(0)
    vocal = AudioSegment.from_file(tts_fp, format="mp3")

    # 2) 배경 코드 생성 (길이를 TTS에 맞춤)
    total_ms = len(vocal)
    background = build_background(total_ms)

    # 3) 믹싱: 배경을 좀 낮추고 보컬을 살림
    vocal = vocal.apply_gain(+2)  # TTS 볼륨 보정
    mix = background.overlay(vocal)

    # 4) 파일로 출력
    out_name = "hodu_song.mp3"
    mix.export(out_name, format="mp3")
    print("완료! 파일 생성:", out_name)

if __name__ == "__main__":
    main()