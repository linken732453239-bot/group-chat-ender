# -*- coding: utf-8 -*-
"""终结群聊争论的一句话生成器"""
import random

REPLIES = [
    # 荒诞裁决型
    "The group chat has voted. I am the group chat. The vote is unanimous. We are all wrong. Goodnight.",
    "Official ruling: this argument is now a family tradition. We will revisit it next Thanksgiving. Dismissed.",
    "I checked the laws of physics. You are both wrong. Physics says so. Physics is always right.",
    # 冷场型
    "Interesting. Now tell me more about your feelings. While you do that, I will be over here, quietly judging you.",
    "I have documented this exchange. It will be used as evidence in the future. You have been warned.",
    "We can solve this the easy way or the hard way. The easy way is: I win. The hard way is also: I win.",
    # 反转型
    "Actually, I just realized I was arguing with a group chat. I am going outside now. Please do not follow me.",
    "This argument has reached its natural conclusion: nobody remembers what we were arguing about. Let us agree to forget.",
    "I was going to make a witty comeback, but then I remembered I am arguing with strangers on the internet. Goodbye.",
    "The group chat has spoken. The group chat is very loud. The group chat is also very wrong. I am leaving.",
]

def main():
    print(random.choice(REPLIES))

if __name__ == '__main__':
    main()
