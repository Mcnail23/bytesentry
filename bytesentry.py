#!/usr/bin/env python3
import sys
import json
import time
import curses
import pyfiglet
from modules.analyzer import calculate_bot_score

def render_big_text(stdscr, text, font="slant", color_pair=1, start_y=2):
    """ Generates and center-aligns massive block fonts using pyfiglet """
    try:
        fig = pyfiglet.Figlet(font=font, width=120)
        art = fig.renderText(text)
        max_y, max_x = stdscr.getmaxyx()
        
        lines = art.splitlines()
        for i, line in enumerate(lines):
            if start_y + i < max_y - 1:
                # Center align calculation
                start_x = max(0, (max_x - len(line)) // 2)
                stdscr.addstr(start_y + i, start_x, line[:max_x-1], curses.color_pair(color_pair) | curses.A_BOLD)
        return len(lines)
    except Exception:
        return 0

def run_mega_loading_sequence(stdscr):
    """ Immersive full-screen multi-stage industrial boot sequence """
    height, width = stdscr.getmaxyx()
    
    # Init Color Matrix
    curses.init_pair(1, 51, 0)   # Neon Cyan
    curses.init_pair(2, 214, 0)  # Industrial Amber
    curses.init_pair(3, 40, 0)   # Neon Green
    curses.init_pair(4, 244, 0)  # Steel Gray
    curses.init_pair(5, 196, 0)  # Crimson Alert

    # ==========================================
    # STAGE 1: ARCHITECT AUTHORIZATION BANNER
    # ==========================================
    stdscr.clear()
    stdscr.box()
    
    # Draw huge title banner
    art_height = render_big_text(stdscr, "S U D A I S", font="speed", color_pair=2, start_y=height // 4 - 2)
    render_big_text(stdscr, "A H M A D", font="speed", color_pair=2, start_y=height // 4 - 2 + art_height)
    
    status_text = ">> SECURITY CORE MASTER AUTHORIZATION RECOGNIZED <<"
    stdscr.addstr(height - 4, (width - len(status_text)) // 2, status_text, curses.color_pair(3) | curses.A_BLINK)
    stdscr.refresh()
    time.sleep(1.8)

    # ==========================================
    # STAGE 2: INTENSE COMPUTATION MATRIX LATCH
    # ==========================================
    stdscr.clear()
    stdscr.box()
    
    # Massive Tool Code Identity Title
    render_big_text(stdscr, "BYTESENTRY v1.2", font="slant", color_pair=1, start_y=3)
    
    boot_logs = [
        "LATCHING PERIMETER ANALYSIS MATRIX HOOKS...",
        "COMPILING HEURISTIC WEIGHT REGISTERS IN MEMORY...",
        "SANDBOX ENVIRONMENT LOCKDOWN: ISOLATED...",
        "STREAMING ON-CHAIN METADATA PROFILE INGESTION CORE...",
        "SYSTEM INTELLIGENCE ENGINE ONLINE."
    ]

    for idx, log in enumerate(boot_logs):
        log_line = f"[ SYSTEM CONFIG ] {log}"
        stdscr.addstr(14 + idx, 6, log_line, curses.color_pair(4))
        
        # Big block layout progression loader bar below logging strings
        for p in range(21):
            bar = "█" * p + "░" * (20 - p)
            percentage_string = f" LOADING PIPELINE CORE: [ {bar} ] {p * 5}% "
            stdscr.addstr(21, (width - len(percentage_string)) // 2, percentage_string, curses.color_pair(1))
            stdscr.refresh()
            time.sleep(0.015)
        
        stdscr.addstr(14 + idx, 2, "[✓]", curses.color_pair(3) | curses.A_BOLD)
        stdscr.refresh()
        time.sleep(0.2)

def draw_massive_dashboard(stdscr, target_data):
    """ Heavy-duty big layout full screen metrics output view """
    height, width = stdscr.getmaxyx()
    stdscr.clear()
    
    # Recalculate Scoring Metrics
    report = calculate_bot_score(target_data)
    score = report["risk_score"]
    
    if score >= 60:
        verdict_color = 5  # Crimson Red
        ascii_logo = "THREAT"
    elif score >= 30:
        verdict_color = 2  # Amber Yellow
        ascii_logo = "WARN"
    else:
        verdict_color = 3  # Green Clear
        ascii_logo = "SAFE"

    # Outer Panel Boundary Setup
    stdscr.attron(curses.color_pair(4))
    stdscr.border(0)
    stdscr.attroff(curses.color_pair(4))

    # HEADER HUD BLOCK
    render_big_text(stdscr, "ANALYSIS DOCK", font="chunky", color_pair=1, start_y=2)
    stdscr.addstr(8, 4, "─" * (width - 8), curses.color_pair(4))
    stdscr.addstr(9, 4, f"CORE SOFTWARE ENGINEER / PLATFORM ARCHITECT: SUDAIS AHMAD DURANI", curses.color_pair(4) | curses.A_ITALIC)
    stdscr.addstr(10, 4, "─" * (width - 8), curses.color_pair(4))

    # LEFT COLUMN: USER RAW TELEMETRY DATA REGISTER
    stdscr.addstr(12, 4, "┌── [ TARGET REGISTRATION NODE DATA ] ──┐", curses.color_pair(1) | curses.A_BOLD)
    stdscr.addstr(14, 4, f" PROFILE HANDLE : @{target_data.get('username')}", curses.color_pair(1))
    stdscr.addstr(15, 4, f" DISPLAY ALIAS  : {target_data.get('nickname')}", curses.color_pair(4))
    stdscr.addstr(16, 4, f" TOTAL METRICS  : F:{target_data.get('followers')} / L:{target_data.get('total_likes')} / V:{target_data.get('video_count')}", curses.color_pair(4))

    # RIGHT COLUMN: SYSTEM VERDICT ALERTS (RENDERED IN GIANT TEXT PLATES)
    stdscr.addstr(12, width // 2, "┌── [ CALCULATED SYSTEM EVALUATION ] ──┐", curses.color_pair(verdict_color) | curses.A_BOLD)
    stdscr.addstr(14, width // 2, f" RISK FACTOR RATIO : {score} / 100 TOTAL POINTS", curses.color_pair(4))
    
    # Print giant text label denoting threat presence level inside console
    render_big_text(stdscr, ascii_logo, font="slant", color_pair=verdict_color, start_y=16)

    # LOWER HUD COMPARTMENT: DIAGNOSTIC LOG MATRIX
    stdscr.addstr(22, 4, "■ CORE RECONNAISSANCE TRACE TELEMETRY FINDINGS BASELINE:", curses.color_pair(1) | curses.A_BOLD)
    if report["findings"]:
        for idx, finding in enumerate(report["findings"][:4]):  # Limit view bounds to top findings safely
            stdscr.addstr(24 + idx, 6, f"⚡ {finding}", curses.color_pair(4))
    else:
        stdscr.addstr(24, 6, "✔ PROTOCOL SANITIZATION LEVEL NOMINAL. NO EXPLOIT PATTERNS DETECTED.", curses.color_pair(3))

    # Operational Console Terminal Intercept Input Command Line Block
    exit_msg = " [ CRITICAL INSPECTION COMPLETE - PUSH ANY CHARACTER INTERFACE TO EXIT TERMINAL UNIT ] "
    stdscr.addstr(height - 2, (width - len(exit_msg)) // 2, exit_msg, curses.color_pair(verdict_color) | curses.A_REVERSE)
    
    stdscr.refresh()
    stdscr.getch()

def run_interactive_wizard():
    print("\033[38;5;214m\033[1m┌──[ BYTESENTRY DEEP PROFILE CAPTURE TERMINAL INPUT ]──┐\033[0m")
    target_data = {}
    target_data["username"] = input("  Target Profile ID  : ").strip()
    target_data["nickname"] = input("  Display Name Alias : ").strip()
    try:
        target_data["followers"] = int(input("  Total Followers    : ") or 0)
        target_data["following"] = int(input("  Total Following    : ") or 0)
        target_data["total_likes"] = int(input("  Total Profile Likes: ") or 0)
        target_data["video_count"] = int(input("  Total Content Posts: ") or 0)
    except ValueError:
        print("\n\033[38;5;196m[-] INPUT REJECTED: Numerical validation failed.\033[0m")
        sys.exit(1)
    target_data["bio"] = ""
    target_data["has_avatar"] = False
    return target_data

def main():
    if len(sys.argv) >= 2:
        input_file = sys.argv[1]
        try:
            with open(input_file, "r") as f:
                target_data = json.load(f)
        except Exception:
            sys.exit(1)
    else:
        target_data = run_interactive_wizard()

    # Launch full-screen curses automation block array
    curses.wrapper(lambda stdscr: (
        curses.curs_set(0),
        run_mega_loading_sequence(stdscr),
        draw_massive_dashboard(stdscr, target_data)
    ))

if __name__ == "__main__":
    main()
