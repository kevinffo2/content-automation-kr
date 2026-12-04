#!/usr/bin/env python3
"""
Content Automation KR
한국어 콘텐츠용 제목/설명/해시태그 생성기
"""

import argparse
import random

def generate_titles(topic: str) -> list:
    templates = [
        f"{topic} 핵심만 딱 정리",
        f"{topic} 이거 모르면 손해",
        f"솔직후기: {topic}",
        f"{topic} 추천하는 이유",
        f"2026년 {topic} 이렇게 하세요",
        f"{topic} 초보도 따라하기",
    ]
    return random.sample(templates, 4)

def generate_description(topic: str) -> str:
    return (
        f"{topic}에 대한 핵심 정보를 정리했습니다.\n"
        "도움이 되셨다면 좋아요와 구독 부탁드립니다!"
    )

def generate_hashtags(topic: str) -> str:
    tag = topic.replace(" ", "")
    return f"#{tag} #유튜브 #쇼츠 #추천 #꿀팁"

def main():
    parser = argparse.ArgumentParser(description="한국어 콘텐츠 자동화 도구")
    parser.add_argument("topic", help="주제 또는 키워드")
    args = parser.parse_args()

    print(f"\n{'='*40}")
    print(f" 주제: {args.topic}")
    print(f"{'='*40}\n")

    print("📌 제목 옵션:")
    for i, title in enumerate(generate_titles(args.topic), 1):
        print(f"  {i}. {title}")

    print(f"\n📝 설명문:\n  {generate_description(args.topic)}")
    print(f"\n🏷️  해시태그:\n  {generate_hashtags(args.topic)}")
    print(f"\n{'='*40}\n")

if __name__ == "__main__":
    main()
