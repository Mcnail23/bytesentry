import re
import json

def calculate_bot_score(profile_data):
    """
    Evaluates TikTok profile metrics against threat intelligence bot heuristics.
    Returns a dictionary containing the risk breakdown and final verdict.
    """
    score = 0
    breakdown = []

    username = profile_data.get("username", "")
    nickname = profile_data.get("nickname", "")
    followers = profile_data.get("followers", 0)
    following = profile_data.get("following", 0)
    heart_count = profile_data.get("total_likes", 0)
    video_count = profile_data.get("video_count", 0)
    bio = profile_data.get("bio", "").strip()
    has_avatar = profile_data.get("has_avatar", True)

    # 1. Inspect Username for Automated Batch Patterns
    # Automated scripts often generate usernames like user583920184
    if re.match(r"^user\d{8,}", username.lower()):
        score += 25
        breakdown.append("[!] High Risk: Username matches default automated script pattern (user + mass digits).")

    # 2. Analyze the Follower-to-Following Ratio
    # Mass-following bots follow thousands of accounts but rarely get followed back
    if following > 1500 and followers < 15:
        score += 30
        breakdown.append("[!] High Risk: Extreme Follower-to-Following ratio discrepancy (Follow-Bot pattern).")
    elif following > 500 and followers == 0:
        score += 20
        breakdown.append("[!] Medium Risk: Account is actively tracking targets with 0 organic followers.")

    # 3. Ghost Engagement Audit
    # Genuine accounts uploading content naturally accumulate sporadic views/likes. Absolute zero indicates a dead node.
    if video_count > 3 and heart_count == 0:
        score += 20
        breakdown.append("[!] High Risk: Post volume exists with absolute zero engagement (Ghost distribution network).")

    # 4. Profile Anonymization / Completeness
    if not bio and not has_avatar:
        score += 15
        breakdown.append("[!] Medium Risk: Zero profile customization (No bio, default avatar).")
    elif not bio:
        score += 5
        breakdown.append("[*] Low Risk: Empty biography field.")

    # 5. String Complexity Analysis on Display Name
    # Checking for high ratio of numeric digits inside the custom nickname string
    if nickname:
        digit_count = sum(c.isdigit() for c in nickname)
        if len(nickname) > 0 and (digit_count / len(nickname)) > 0.4:
            score += 10
            breakdown.append("[!] Medium Risk: Display name contains an unnaturally high density of numeric strings.")

    # Determine Verdict based on Cumulative Threat Score
    if score >= 60:
        verdict = "HIGHLY SUSPICIOUS (Likely Bot/Fake)"
        color_code = "\033[91m"  # Red
    elif score >= 30:
        verdict = "SUSPICIOUS (Needs Manual Verification)"
        color_code = "\033[93m"  # Yellow
    else:
        verdict = "LOW RISK (Likely Genuine Account)"
        color_code = "\033[92m"  # Green

    return {
        "target": username,
        "risk_score": score,
        "verdict": verdict,
        "color": color_code,
        "findings": breakdown
    }
