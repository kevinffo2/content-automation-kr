#!/usr/bin/env python3
"""
Content Automation KR
한국어/영어 콘텐츠용 제목·설명·해시태그·스크립트 생성기
"""

import argparse
import random

def generate_titles(topic: str, lang: str = "ko") -> list:
    if lang == "ko":
        templates = [
            f"{topic} 핵심만 딱 정리",
            f"{topic} 이거 모르면 손해",
            f"솔직후기: {topic}",
            f"{topic} 추천하는 이유 TOP 3",
            f"2026년 {topic} 이렇게 하세요",
            f"{topic} 초보도 따라하기 쉬운 방법",
        ]
    else:
        templates = [
            f"The Ultimate Guide to {topic}",
            f"{topic}: What Nobody Tells You",
            f"How I Use {topic} Every Day",
            f"Best {topic} Tips for 2026",
            f"{topic} Made Simple",
        ]
    return random.sample(templates, min(4, len(templates)))

def generate_description(topic: str, lang: str = "ko") -> str:
    if lang == "ko":
        return f"{topic}에 대한 핵심 정보를 정리했습니다.\n도움이 되셨다면 좋아요와 구독 부탁드립니다!"
    else:
        return f"Everything you need to know about {topic}.\nLike and subscribe for more!"

def generate_hashtags(topic: str, lang: str = "ko") -> str:
    tag = topic.replace(" ", "")
    if lang == "ko":
        return f"#{tag} #유튜브 #쇼츠 #추천 #꿀팁"
    else:
        return f"#{tag} #YouTube #Shorts #Tips #ContentCreator"

def generate_script(topic: str, lang: str = "ko") -> str:
    if lang == "ko":
        return (
            f"1. 인트로: {topic}이 왜 중요한지\n"
            f"2. 핵심 포인트 3가지\n"
            f"3. 실전 예시\n"
            f"4. 마무리 + 구독 유도"
        )
    else:
        return (
            f"1. Hook: Why {topic} matters\n"
            f"2. 3 key tips\n"
            f"3. Example\n"
            f"4. Call to action"
        )

def main():
    parser = argparse.ArgumentParser(description="콘텐츠 자동화 도구")
    parser.add_argument("topic", help="주제 또는 키워드")
    parser.add_argument("--lang", default="ko", choices=["ko", "en"], help="언어 (ko/en)")
    args = parser.parse_args()

    print(f"\n{'='*45}")
    print(f" 주제: {args.topic}  |  언어: {args.lang}")
    print(f"{'='*45}\n")

    print("📌 제목 옵션:")
    for i, title in enumerate(generate_titles(args.topic, args.lang), 1):
        print(f"  {i}. {title}")

    print(f"\n📝 설명문:\n  {generate_description(args.topic, args.lang)}")
    print(f"\n🏷️  해시태그:\n  {generate_hashtags(args.topic, args.lang)}")
    print(f"\n🎬 스크립트 아웃라인:\n{generate_script(args.topic, args.lang)}")
    print(f"\n{'='*45}\n")

if __name__ == "__main__":
    main()
